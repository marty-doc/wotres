# FlagModel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/FlagModel
- **Objects:** 50
- **Updated:** 2026-12-02 10:56:51

## Objects

### FlagModel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/FlagModel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AnimationSequence", 
    "BigWorld", 
    "FlagModel", 
    "FlagSettings", 
    "Matrix", 
    "absolute_import", 
    "namedtuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### FlagModel.FlagModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "changeFlagColor", 
    "model", 
    "setupFlag", 
    "startFlagAnimation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### FlagModel.FlagModel.changeFlagColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, color)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.FlagModel"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.FlagModel.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.FlagModel"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.FlagModel.setupFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, flagSettings, color)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.FlagModel"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.FlagModel.startFlagAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.FlagModel"
}

**Additional Topics:** Animation, Equipment and Consumables

### FlagModel.FlagSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

FlagSettings(flagCompounModel, flagAlias, flagAnim, flagBackgroundTex, flagEmblemTex, flagEmblemTexCoords, spaceID)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "flagAlias", 
    "flagAnim", 
    "flagBackgroundTex", 
    "flagCompounModel", 
    "flagEmblemTex", 
    "flagEmblemTexCoords", 
    "spaceID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### FlagModel.FlagSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.FlagSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### FlagModel.FlagSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new FlagSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.FlagSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### FlagModel.FlagSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new FlagSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.FlagSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### FlagModel.FlagSettings.flagAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.FlagSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### FlagModel.FlagSettings.flagAnim

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.FlagSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### FlagModel.FlagSettings.flagBackgroundTex

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.FlagSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### FlagModel.FlagSettings.flagCompounModel

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.FlagSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### FlagModel.FlagSettings.flagEmblemTex

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.FlagSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### FlagModel.FlagSettings.flagEmblemTexCoords

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.FlagSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### FlagModel.FlagSettings.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.FlagSettings"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### FlagModel.Matrix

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

### FlagModel.Matrix.applyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### FlagModel.Matrix.applyToAxis

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.applyToOrigin

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### FlagModel.Matrix.applyV4Point

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.applyVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.determinant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get(self: Math.Matrix, arg0: int, arg1: int) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.getElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.invert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.invertOrthonormal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.lookAt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FlagModel.Matrix.orthogonalProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.perspectiveProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.postMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.preMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.roll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.setElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.setIdentity

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### FlagModel.Matrix.setRotateX

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.setRotateY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.setRotateYPR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.setRotateZ

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.setScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.setTranslate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### FlagModel.Matrix.setZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.Matrix.translation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### FlagModel.Matrix.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.Matrix"
}

**Additional Topics:** Equipment and Consumables

### FlagModel.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- FlagModel.Matrix - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.preMultiply (Runtime class dictionary)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.perspectiveProjection (Runtime class dictionary)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.set (Runtime class dictionary)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.get (Runtime class dictionary)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.applyVector (Runtime class dictionary)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.setElement (Runtime class dictionary)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.setScale (Runtime class dictionary)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.applyToAxis (Runtime class dictionary)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.postMultiply (Runtime class dictionary)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.lookAt (Runtime class dictionary)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.invertOrthonormal (Runtime class dictionary)
- FlagModel.Matrix - **DECLARES_PROPERTY** -> FlagModel.Matrix.pitch (Runtime property descriptor)
- FlagModel.Matrix - **DECLARES_PROPERTY** -> FlagModel.Matrix.translation (Runtime property descriptor)
- FlagModel.Matrix - **DECLARES_PROPERTY** -> FlagModel.Matrix.yaw (Runtime property descriptor)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.setRotateY (Runtime class dictionary)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.setRotateX (Runtime class dictionary)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.setTranslate (Runtime class dictionary)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.setRotateZ (Runtime class dictionary)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.applyToOrigin (Runtime class dictionary)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.orthogonalProjection (Runtime class dictionary)
- FlagModel.Matrix - **DECLARES_PROPERTY** -> FlagModel.Matrix.scale (Runtime property descriptor)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.applyV4Point (Runtime class dictionary)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.getElement (Runtime class dictionary)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.setRotateYPR (Runtime class dictionary)
- FlagModel.Matrix - **DECLARES_PROPERTY** -> FlagModel.Matrix.roll (Runtime property descriptor)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.invert (Runtime class dictionary)
- FlagModel.Matrix - **DECLARES_PROPERTY** -> FlagModel.Matrix.determinant (Runtime property descriptor)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.setZero (Runtime class dictionary)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.applyPoint (Runtime class dictionary)
- FlagModel.Matrix - **DECLARES_PROPERTY** -> FlagModel.Matrix.isMirrored (Runtime property descriptor)
- FlagModel.Matrix - **DECLARES_METHOD** -> FlagModel.Matrix.setIdentity (Runtime class dictionary)
- FlagModel.FlagSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- FlagModel.FlagSettings - **DECLARES_METHOD** -> FlagModel.FlagSettings._make (Runtime class dictionary)
- FlagModel.FlagSettings - **DECLARES_PROPERTY** -> FlagModel.FlagSettings.flagEmblemTex (Runtime property descriptor)
- FlagModel.FlagSettings - **DECLARES_PROPERTY** -> FlagModel.FlagSettings.spaceID (Runtime property descriptor)
- FlagModel.FlagSettings - **DECLARES_METHOD** -> FlagModel.FlagSettings._replace (Runtime class dictionary)
- FlagModel.FlagSettings - **DECLARES_METHOD** -> FlagModel.FlagSettings._asdict (Runtime class dictionary)
- FlagModel.FlagSettings - **DECLARES_PROPERTY** -> FlagModel.FlagSettings.flagAlias (Runtime property descriptor)
- FlagModel.FlagSettings - **DECLARES_PROPERTY** -> FlagModel.FlagSettings.flagCompounModel (Runtime property descriptor)
- FlagModel.FlagSettings - **DECLARES_PROPERTY** -> FlagModel.FlagSettings.flagAnim (Runtime property descriptor)
- FlagModel.FlagSettings - **DECLARES_PROPERTY** -> FlagModel.FlagSettings.flagEmblemTexCoords (Runtime property descriptor)
- FlagModel.FlagSettings - **DECLARES_PROPERTY** -> FlagModel.FlagSettings.flagBackgroundTex (Runtime property descriptor)
- FlagModel.FlagModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- FlagModel.FlagModel - **DECLARES_METHOD** -> FlagModel.FlagModel.changeFlagColor (Runtime class dictionary)
- FlagModel.FlagModel - **DECLARES_METHOD** -> FlagModel.FlagModel.startFlagAnimation (Runtime class dictionary)
- FlagModel.FlagModel - **DECLARES_PROPERTY** -> FlagModel.FlagModel.model (Runtime property descriptor)
- FlagModel.FlagModel - **DECLARES_METHOD** -> FlagModel.FlagModel.setupFlag (Runtime class dictionary)
- FlagModel - **IMPORTS** -> AnimationSequence (Runtime module namespace reference)
- FlagModel - **IMPORTS** -> BigWorld (Runtime module namespace reference)