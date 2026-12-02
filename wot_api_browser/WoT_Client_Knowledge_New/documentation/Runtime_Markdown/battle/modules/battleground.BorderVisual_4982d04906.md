# battleground.BorderVisual

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battleground.BorderVisual
- **Objects:** 94
- **Updated:** 2026-12-02 10:57:49

## Objects

### battleground.BorderVisual

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/battleground/BorderVisual.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BORDER_VISUAL_TAG", 
    "BigWorld", 
    "BorderVisual", 
    "CONFIG_FILE", 
    "DashesParams", 
    "Matrix", 
    "ModelSetting", 
    "ResMgr", 
    "SECTOR_EDGE_STATE", 
    "Vector3", 
    "VisualSetting", 
    "_readModelSetting", 
    "_readVisualSettings", 
    "_xml", 
    "absolute_import", 
    "division", 
    "g_borderVisualSettings", 
    "math", 
    "math_utils", 
    "namedtuple", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.BORDER_VISUAL_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

SectorBorderVisual

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.BorderVisual

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BorderVisual__DEFAULT_DASH_COLOR", 
    "_BorderVisual__DEFAULT_DASH_SIZE", 
    "_BorderVisual__getDashesParams", 
    "create", 
    "destroy", 
    "showState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.BorderVisual._BorderVisual__getDashesParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, edgeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.BorderVisual"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.BorderVisual.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.BorderVisual"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.BorderVisual.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.BorderVisual"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.BorderVisual.BorderVisual.showState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, edgeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.BorderVisual"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.CONFIG_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/dynamic_objects.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battleground.BorderVisual.DashesParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

DashesParams(size, color, shift, offset)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "color", 
    "offset", 
    "shift", 
    "size"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.DashesParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.DashesParams"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.DashesParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new DashesParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.DashesParams"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.DashesParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new DashesParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.DashesParams"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.DashesParams.color

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.DashesParams"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.DashesParams.offset

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.DashesParams"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.DashesParams.shift

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.DashesParams"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.DashesParams.size

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.DashesParams"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix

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

### battleground.BorderVisual.Matrix.applyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.BorderVisual.Matrix.applyToAxis

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.applyToOrigin

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### battleground.BorderVisual.Matrix.applyV4Point

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.applyVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.determinant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get(self: Math.Matrix, arg0: int, arg1: int) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.getElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.invert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.invertOrthonormal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.lookAt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battleground.BorderVisual.Matrix.orthogonalProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.perspectiveProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.postMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.preMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.roll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.setElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.setIdentity

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### battleground.BorderVisual.Matrix.setRotateX

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.setRotateY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.setRotateYPR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.setRotateZ

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.setScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.setTranslate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### battleground.BorderVisual.Matrix.setZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Matrix.translation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### battleground.BorderVisual.Matrix.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.ModelSetting

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ModelSetting(scale, spacing, color)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "color", 
    "scale", 
    "spacing"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### battleground.BorderVisual.ModelSetting._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.ModelSetting"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### battleground.BorderVisual.ModelSetting._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ModelSetting object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.ModelSetting"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### battleground.BorderVisual.ModelSetting._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ModelSetting object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.ModelSetting"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### battleground.BorderVisual.ModelSetting.color

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.ModelSetting"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### battleground.BorderVisual.ModelSetting.scale

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.ModelSetting"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### battleground.BorderVisual.ModelSetting.spacing

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.ModelSetting"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### battleground.BorderVisual.SECTOR_EDGE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "DANGER", 
    "NONE", 
    "SAFE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Vector3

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

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### battleground.BorderVisual.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### battleground.BorderVisual.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### battleground.BorderVisual.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### battleground.BorderVisual.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battleground.BorderVisual.Vector3"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.VisualSetting

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VisualSetting(modelPath, overTerrainHeight, modelSettings)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "modelPath", 
    "modelSettings", 
    "overTerrainHeight"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Maps and Environment

### battleground.BorderVisual.VisualSetting._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.VisualSetting"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.VisualSetting._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VisualSetting object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.VisualSetting"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.VisualSetting._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VisualSetting object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.BorderVisual.VisualSetting"
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.VisualSetting.modelPath

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.VisualSetting"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### battleground.BorderVisual.VisualSetting.modelSettings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.VisualSetting"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battleground.BorderVisual.VisualSetting.overTerrainHeight

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.VisualSetting"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battleground.BorderVisual._readModelSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### battleground.BorderVisual._readVisualSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battleground.BorderVisual.g_borderVisualSettings

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "modelPath", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "overTerrainHeight", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "modelSettings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "battleground.BorderVisual.VisualSetting"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battleground.BorderVisual.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battleground.BorderVisual.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- battleground.BorderVisual.Matrix - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.preMultiply (Runtime class dictionary)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.perspectiveProjection (Runtime class dictionary)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.set (Runtime class dictionary)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.get (Runtime class dictionary)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.applyVector (Runtime class dictionary)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.setElement (Runtime class dictionary)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.setScale (Runtime class dictionary)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.applyToAxis (Runtime class dictionary)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.postMultiply (Runtime class dictionary)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.lookAt (Runtime class dictionary)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.invertOrthonormal (Runtime class dictionary)
- battleground.BorderVisual.Matrix - **DECLARES_PROPERTY** -> battleground.BorderVisual.Matrix.pitch (Runtime property descriptor)
- battleground.BorderVisual.Matrix - **DECLARES_PROPERTY** -> battleground.BorderVisual.Matrix.translation (Runtime property descriptor)
- battleground.BorderVisual.Matrix - **DECLARES_PROPERTY** -> battleground.BorderVisual.Matrix.yaw (Runtime property descriptor)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.setRotateY (Runtime class dictionary)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.setRotateX (Runtime class dictionary)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.setTranslate (Runtime class dictionary)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.setRotateZ (Runtime class dictionary)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.applyToOrigin (Runtime class dictionary)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.orthogonalProjection (Runtime class dictionary)
- battleground.BorderVisual.Matrix - **DECLARES_PROPERTY** -> battleground.BorderVisual.Matrix.scale (Runtime property descriptor)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.applyV4Point (Runtime class dictionary)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.getElement (Runtime class dictionary)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.setRotateYPR (Runtime class dictionary)
- battleground.BorderVisual.Matrix - **DECLARES_PROPERTY** -> battleground.BorderVisual.Matrix.roll (Runtime property descriptor)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.invert (Runtime class dictionary)
- battleground.BorderVisual.Matrix - **DECLARES_PROPERTY** -> battleground.BorderVisual.Matrix.determinant (Runtime property descriptor)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.setZero (Runtime class dictionary)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.applyPoint (Runtime class dictionary)
- battleground.BorderVisual.Matrix - **DECLARES_PROPERTY** -> battleground.BorderVisual.Matrix.isMirrored (Runtime property descriptor)
- battleground.BorderVisual.Matrix - **DECLARES_METHOD** -> battleground.BorderVisual.Matrix.setIdentity (Runtime class dictionary)
- battleground.BorderVisual.BorderVisual - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.BorderVisual.BorderVisual - **DECLARES_METHOD** -> battleground.BorderVisual.BorderVisual.showState (Runtime class dictionary)
- battleground.BorderVisual.BorderVisual - **DECLARES_METHOD** -> battleground.BorderVisual.BorderVisual.create (Runtime class dictionary)
- battleground.BorderVisual.BorderVisual - **DECLARES_METHOD** -> battleground.BorderVisual.BorderVisual._BorderVisual__getDashesParams (Runtime class dictionary)
- battleground.BorderVisual.BorderVisual - **DECLARES_METHOD** -> battleground.BorderVisual.BorderVisual.destroy (Runtime class dictionary)
- battleground.BorderVisual.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- battleground.BorderVisual.Vector3 - **DECLARES_METHOD** -> battleground.BorderVisual.Vector3.set (Runtime class dictionary)
- battleground.BorderVisual.Vector3 - **DECLARES_METHOD** -> battleground.BorderVisual.Vector3.flatDistTo (Runtime class dictionary)
- battleground.BorderVisual.Vector3 - **DECLARES_METHOD** -> battleground.BorderVisual.Vector3.distTo (Runtime class dictionary)
- battleground.BorderVisual.Vector3 - **DECLARES_PROPERTY** -> battleground.BorderVisual.Vector3.pitch (Runtime property descriptor)
- battleground.BorderVisual.Vector3 - **DECLARES_METHOD** -> battleground.BorderVisual.Vector3.distSqrTo (Runtime class dictionary)
- battleground.BorderVisual.Vector3 - **DECLARES_METHOD** -> battleground.BorderVisual.Vector3.cross2D (Runtime class dictionary)
- battleground.BorderVisual.Vector3 - **DECLARES_METHOD** -> battleground.BorderVisual.Vector3.scale (Runtime class dictionary)
- battleground.BorderVisual.Vector3 - **DECLARES_METHOD** -> battleground.BorderVisual.Vector3.angle (Runtime class dictionary)
- battleground.BorderVisual.Vector3 - **DECLARES_METHOD** -> battleground.BorderVisual.Vector3.setVector (Runtime class dictionary)
- battleground.BorderVisual.Vector3 - **DECLARES_PROPERTY** -> battleground.BorderVisual.Vector3.yaw (Runtime property descriptor)
- battleground.BorderVisual.Vector3 - **DECLARES_METHOD** -> battleground.BorderVisual.Vector3.getVector (Runtime class dictionary)
- battleground.BorderVisual.Vector3 - **DECLARES_METHOD** -> battleground.BorderVisual.Vector3.isZero (Runtime class dictionary)
- battleground.BorderVisual.Vector3 - **DECLARES_PROPERTY** -> battleground.BorderVisual.Vector3.lengthSquared (Runtime property descriptor)
- battleground.BorderVisual.Vector3 - **DECLARES_METHOD** -> battleground.BorderVisual.Vector3.tuple (Runtime class dictionary)
- battleground.BorderVisual.Vector3 - **DECLARES_METHOD** -> battleground.BorderVisual.Vector3.normalise (Runtime class dictionary)
- battleground.BorderVisual.Vector3 - **DECLARES_METHOD** -> battleground.BorderVisual.Vector3.setPitchYaw (Runtime class dictionary)
- battleground.BorderVisual.Vector3 - **DECLARES_PROPERTY** -> battleground.BorderVisual.Vector3.isReference (Runtime property descriptor)
- battleground.BorderVisual.Vector3 - **DECLARES_PROPERTY** -> battleground.BorderVisual.Vector3.z (Runtime property descriptor)
- battleground.BorderVisual.Vector3 - **DECLARES_METHOD** -> battleground.BorderVisual.Vector3.list (Runtime class dictionary)
- battleground.BorderVisual.Vector3 - **DECLARES_METHOD** -> battleground.BorderVisual.Vector3.signedAngle (Runtime class dictionary)
- battleground.BorderVisual.Vector3 - **DECLARES_METHOD** -> battleground.BorderVisual.Vector3.flatDistSqrTo (Runtime class dictionary)
- battleground.BorderVisual.Vector3 - **DECLARES_PROPERTY** -> battleground.BorderVisual.Vector3.length (Runtime property descriptor)
- battleground.BorderVisual.Vector3 - **DECLARES_PROPERTY** -> battleground.BorderVisual.Vector3.y (Runtime property descriptor)
- battleground.BorderVisual.Vector3 - **DECLARES_PROPERTY** -> battleground.BorderVisual.Vector3.x (Runtime property descriptor)
- battleground.BorderVisual.Vector3 - **DECLARES_METHOD** -> battleground.BorderVisual.Vector3.dot (Runtime class dictionary)
- battleground.BorderVisual - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- battleground.BorderVisual - **EXPOSES_RUNTIME_INSTANCE** -> battleground.BorderVisual.VisualSetting (Instance found in module global namespace)
- battleground.BorderVisual.ModelSetting - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- battleground.BorderVisual.ModelSetting - **DECLARES_PROPERTY** -> battleground.BorderVisual.ModelSetting.scale (Runtime property descriptor)
- battleground.BorderVisual.ModelSetting - **DECLARES_METHOD** -> battleground.BorderVisual.ModelSetting._make (Runtime class dictionary)
- battleground.BorderVisual.ModelSetting - **DECLARES_PROPERTY** -> battleground.BorderVisual.ModelSetting.spacing (Runtime property descriptor)
- battleground.BorderVisual.ModelSetting - **DECLARES_METHOD** -> battleground.BorderVisual.ModelSetting._replace (Runtime class dictionary)
- battleground.BorderVisual.ModelSetting - **DECLARES_METHOD** -> battleground.BorderVisual.ModelSetting._asdict (Runtime class dictionary)
- battleground.BorderVisual.ModelSetting - **DECLARES_PROPERTY** -> battleground.BorderVisual.ModelSetting.color (Runtime property descriptor)
- battleground.BorderVisual - **IMPORTS** -> items._xml (Runtime module namespace reference)
- battleground.BorderVisual.VisualSetting - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- battleground.BorderVisual.VisualSetting - **DECLARES_METHOD** -> battleground.BorderVisual.VisualSetting._make (Runtime class dictionary)
- battleground.BorderVisual.VisualSetting - **DECLARES_PROPERTY** -> battleground.BorderVisual.VisualSetting.modelSettings (Runtime property descriptor)
- battleground.BorderVisual.VisualSetting - **DECLARES_METHOD** -> battleground.BorderVisual.VisualSetting._replace (Runtime class dictionary)
- battleground.BorderVisual.VisualSetting - **DECLARES_PROPERTY** -> battleground.BorderVisual.VisualSetting.modelPath (Runtime property descriptor)
- battleground.BorderVisual.VisualSetting - **DECLARES_METHOD** -> battleground.BorderVisual.VisualSetting._asdict (Runtime class dictionary)
- battleground.BorderVisual.VisualSetting - **DECLARES_PROPERTY** -> battleground.BorderVisual.VisualSetting.overTerrainHeight (Runtime property descriptor)
- battleground.BorderVisual.SECTOR_EDGE_STATE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battleground.BorderVisual - **IMPORTS** -> math_utils (Runtime module namespace reference)
- battleground.BorderVisual - **IMPORTS** -> math (Runtime module namespace reference)
- battleground.BorderVisual.DashesParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- battleground.BorderVisual.DashesParams - **DECLARES_METHOD** -> battleground.BorderVisual.DashesParams._make (Runtime class dictionary)
- battleground.BorderVisual.DashesParams - **DECLARES_METHOD** -> battleground.BorderVisual.DashesParams._replace (Runtime class dictionary)
- battleground.BorderVisual.DashesParams - **DECLARES_METHOD** -> battleground.BorderVisual.DashesParams._asdict (Runtime class dictionary)
- battleground.BorderVisual.DashesParams - **DECLARES_PROPERTY** -> battleground.BorderVisual.DashesParams.offset (Runtime property descriptor)
- battleground.BorderVisual.DashesParams - **DECLARES_PROPERTY** -> battleground.BorderVisual.DashesParams.size (Runtime property descriptor)
- battleground.BorderVisual.DashesParams - **DECLARES_PROPERTY** -> battleground.BorderVisual.DashesParams.shift (Runtime property descriptor)
- battleground.BorderVisual.DashesParams - **DECLARES_PROPERTY** -> battleground.BorderVisual.DashesParams.color (Runtime property descriptor)
- battleground.BorderVisual - **IMPORTS** -> BigWorld (Runtime module namespace reference)