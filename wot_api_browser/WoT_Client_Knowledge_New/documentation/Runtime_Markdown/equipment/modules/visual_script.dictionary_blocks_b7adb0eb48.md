# visual_script.dictionary_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script.dictionary_blocks
- **Objects:** 190
- **Updated:** 2026-12-02 11:23:33

## Objects

### visual_script.dictionary_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/dictionary_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "ALLOWED_DATA_TYPES", 
    "ASPECT", 
    "AddToDictionary", 
    "Block", 
    "Dictionary", 
    "DictionaryMeta", 
    "EDITOR_TYPE", 
    "EmptyDictionary", 
    "GetFromDictionary", 
    "GetKeysFromDictionary", 
    "InitParam", 
    "IsInDictionary", 
    "LOG_ERROR", 
    "Matrix", 
    "Meta", 
    "RemoveFromDictionary", 
    "SLOT_TYPE", 
    "VScriptType", 
    "Vector2", 
    "Vector3", 
    "Vector4", 
    "absolute_import", 
    "arrayOf", 
    "base64compat", 
    "buildStrKeysValue", 
    "errorVScript", 
    "long", 
    "pickle", 
    "typing", 
    "weakref"
  ]
}

### visual_script.dictionary_blocks.ASPECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.dictionary_blocks.AddToDictionary

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_exec", 
    "blockAspects", 
    "captionText", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.dictionary_blocks.DictionaryMeta"
  ]
}

### visual_script.dictionary_blocks.AddToDictionary._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.AddToDictionary"
}

### visual_script.dictionary_blocks.AddToDictionary.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.AddToDictionary"
}

### visual_script.dictionary_blocks.AddToDictionary.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.AddToDictionary"
}

**Additional Topics:** Localization and Text

### visual_script.dictionary_blocks.AddToDictionary.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.AddToDictionary"
}

### visual_script.dictionary_blocks.Block

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_getInitParams", 
    "_getSlots", 
    "_makeDataInputSlot", 
    "_makeDataOutputSlot", 
    "_makeEventInputSlot", 
    "_makeEventOutputSlot", 
    "_writeLog", 
    "blockId", 
    "captionText", 
    "isOnFinishScriptCallRequired", 
    "isOnStartScriptCallRequired", 
    "onFinishScript", 
    "onStartScript", 
    "planName", 
    "validate", 
    "validateAllRequired"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script.dictionary_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Block"
}

### visual_script.dictionary_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Block"
}

### visual_script.dictionary_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Block"
}

**Additional Topics:** Controls and Input

### visual_script.dictionary_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Block"
}

### visual_script.dictionary_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Block"
}

**Additional Topics:** Events and Handlers, Controls and Input

### visual_script.dictionary_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Block"
}

**Additional Topics:** Events and Handlers

### visual_script.dictionary_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Block"
}

### visual_script.dictionary_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Block"
}

### visual_script.dictionary_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Block"
}

**Additional Topics:** Localization and Text

### visual_script.dictionary_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Block"
}

**Additional Topics:** Client-Server Communication

### visual_script.dictionary_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Block"
}

**Additional Topics:** Client-Server Communication

### visual_script.dictionary_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Block"
}

### visual_script.dictionary_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Block"
}

### visual_script.dictionary_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Block"
}

### visual_script.dictionary_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Block"
}

**Additional Topics:** Security and Validation

### visual_script.dictionary_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Block"
}

**Additional Topics:** Security and Validation

### visual_script.dictionary_blocks.Dictionary

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "vs_aspects", 
    "vs_connectionColor", 
    "vs_fromString", 
    "vs_toString"
  ], 
  "bases": [
    "visual_script.type.VScriptType", 
    "__builtin__.dict"
  ]
}

### visual_script.dictionary_blocks.Dictionary.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Dictionary"
}

### visual_script.dictionary_blocks.Dictionary.vs_connectionColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Dictionary"
}

**Additional Topics:** Networking and Protocols

### visual_script.dictionary_blocks.Dictionary.vs_fromString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, str_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Dictionary"
}

### visual_script.dictionary_blocks.Dictionary.vs_toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Dictionary"
}

### visual_script.dictionary_blocks.DictionaryMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script.dictionary_blocks.DictionaryMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.DictionaryMeta"
}

### visual_script.dictionary_blocks.DictionaryMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.DictionaryMeta"
}

### visual_script.dictionary_blocks.DictionaryMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.DictionaryMeta"
}

### visual_script.dictionary_blocks.EDITOR_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLEX_KEY_SELECTOR", 
    "ENUM_SELECTOR", 
    "NONE", 
    "STR_KEY_SELECTOR", 
    "VEHICLE_NAME_SELECTOR", 
    "VEHICLE_PRESET_SELECTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.dictionary_blocks.EmptyDictionary

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_get", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.dictionary_blocks.DictionaryMeta"
  ]
}

### visual_script.dictionary_blocks.EmptyDictionary._get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.EmptyDictionary"
}

### visual_script.dictionary_blocks.EmptyDictionary.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.EmptyDictionary"
}

### visual_script.dictionary_blocks.GetFromDictionary

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getArrayValue", 
    "_getValue", 
    "blockAspects", 
    "captionText", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.dictionary_blocks.DictionaryMeta"
  ]
}

### visual_script.dictionary_blocks.GetFromDictionary._getArrayValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.GetFromDictionary"
}

### visual_script.dictionary_blocks.GetFromDictionary._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.GetFromDictionary"
}

### visual_script.dictionary_blocks.GetFromDictionary.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.GetFromDictionary"
}

### visual_script.dictionary_blocks.GetFromDictionary.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.GetFromDictionary"
}

**Additional Topics:** Localization and Text

### visual_script.dictionary_blocks.GetFromDictionary.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.GetFromDictionary"
}

### visual_script.dictionary_blocks.GetKeysFromDictionary

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getKeys", 
    "blockAspects", 
    "captionText"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.dictionary_blocks.DictionaryMeta"
  ]
}

### visual_script.dictionary_blocks.GetKeysFromDictionary._getKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.GetKeysFromDictionary"
}

### visual_script.dictionary_blocks.GetKeysFromDictionary.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.GetKeysFromDictionary"
}

### visual_script.dictionary_blocks.GetKeysFromDictionary.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.GetKeysFromDictionary"
}

**Additional Topics:** Localization and Text

### visual_script.dictionary_blocks.InitParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.dictionary_blocks.IsInDictionary

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_checkKey", 
    "blockAspects", 
    "captionText", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.dictionary_blocks.DictionaryMeta"
  ]
}

### visual_script.dictionary_blocks.IsInDictionary._checkKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.IsInDictionary"
}

### visual_script.dictionary_blocks.IsInDictionary.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.IsInDictionary"
}

### visual_script.dictionary_blocks.IsInDictionary.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.IsInDictionary"
}

**Additional Topics:** Localization and Text

### visual_script.dictionary_blocks.IsInDictionary.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.IsInDictionary"
}

### visual_script.dictionary_blocks.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.dictionary_blocks.Matrix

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

### visual_script.dictionary_blocks.Matrix.applyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

**Additional Topics:** Entities and Components, User Interface

### visual_script.dictionary_blocks.Matrix.applyToAxis

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.applyToOrigin

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

**Additional Topics:** Localization and Text

### visual_script.dictionary_blocks.Matrix.applyV4Point

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.applyVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.determinant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get(self: Math.Matrix, arg0: int, arg1: int) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.getElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.invert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.invertOrthonormal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.lookAt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

**Additional Topics:** User Interface

### visual_script.dictionary_blocks.Matrix.orthogonalProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.perspectiveProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.postMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.preMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.roll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.setElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.setIdentity

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### visual_script.dictionary_blocks.Matrix.setRotateX

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.setRotateY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.setRotateYPR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.setRotateZ

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.setScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.setTranslate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

**Additional Topics:** Localization and Text

### visual_script.dictionary_blocks.Matrix.setZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Matrix.translation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

**Additional Topics:** Localization and Text

### visual_script.dictionary_blocks.Matrix.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Matrix"
}

### visual_script.dictionary_blocks.Meta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon", 
    "blockModule", 
    "blockName", 
    "initParams", 
    "mode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.dictionary_blocks.Meta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Meta"
}

### visual_script.dictionary_blocks.Meta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Meta"
}

### visual_script.dictionary_blocks.Meta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Meta"
}

### visual_script.dictionary_blocks.Meta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Meta"
}

### visual_script.dictionary_blocks.Meta.blockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Meta"
}

### visual_script.dictionary_blocks.Meta.blockName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Meta"
}

### visual_script.dictionary_blocks.Meta.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Meta"
}

### visual_script.dictionary_blocks.Meta.mode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Meta"
}

**Additional Topics:** Battle Modes and Scenarios

### visual_script.dictionary_blocks.RemoveFromDictionary

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_executeArray", 
    "_executeValue", 
    "blockAspects", 
    "captionText", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.dictionary_blocks.DictionaryMeta"
  ]
}

### visual_script.dictionary_blocks.RemoveFromDictionary._executeArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.RemoveFromDictionary"
}

### visual_script.dictionary_blocks.RemoveFromDictionary._executeValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.RemoveFromDictionary"
}

### visual_script.dictionary_blocks.RemoveFromDictionary.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.RemoveFromDictionary"
}

### visual_script.dictionary_blocks.RemoveFromDictionary.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.RemoveFromDictionary"
}

**Additional Topics:** Localization and Text

### visual_script.dictionary_blocks.RemoveFromDictionary.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.RemoveFromDictionary"
}

### visual_script.dictionary_blocks.SLOT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.dictionary_blocks.VScriptType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "slotType", 
    "vs_aspects", 
    "vs_connectionColor", 
    "vs_editor", 
    "vs_equals", 
    "vs_fromString", 
    "vs_iconConnected", 
    "vs_iconDisconnected", 
    "vs_name", 
    "vs_pyType", 
    "vs_toString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.dictionary_blocks.VScriptType.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.VScriptType"
}

### visual_script.dictionary_blocks.VScriptType.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.VScriptType"
}

### visual_script.dictionary_blocks.VScriptType.vs_connectionColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.VScriptType"
}

**Additional Topics:** Networking and Protocols

### visual_script.dictionary_blocks.VScriptType.vs_editor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.VScriptType"
}

### visual_script.dictionary_blocks.VScriptType.vs_equals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.VScriptType"
}

### visual_script.dictionary_blocks.VScriptType.vs_fromString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, str_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.VScriptType"
}

### visual_script.dictionary_blocks.VScriptType.vs_iconConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.VScriptType"
}

### visual_script.dictionary_blocks.VScriptType.vs_iconDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.VScriptType"
}

### visual_script.dictionary_blocks.VScriptType.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.VScriptType"
}

### visual_script.dictionary_blocks.VScriptType.vs_pyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.VScriptType"
}

### visual_script.dictionary_blocks.VScriptType.vs_toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.VScriptType"
}

### visual_script.dictionary_blocks.Vector2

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

### visual_script.dictionary_blocks.Vector2.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

### visual_script.dictionary_blocks.Vector2.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

**Additional Topics:** Store and Purchases

### visual_script.dictionary_blocks.Vector2.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

**Additional Topics:** Controls and Input

### visual_script.dictionary_blocks.Vector2.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

**Additional Topics:** Controls and Input

### visual_script.dictionary_blocks.Vector2.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

**Additional Topics:** Store and Purchases

### visual_script.dictionary_blocks.Vector2.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

### visual_script.dictionary_blocks.Vector2.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

### visual_script.dictionary_blocks.Vector2.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector2) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

### visual_script.dictionary_blocks.Vector2.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

### visual_script.dictionary_blocks.Vector2.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

### visual_script.dictionary_blocks.Vector2.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

### visual_script.dictionary_blocks.Vector2.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

### visual_script.dictionary_blocks.Vector2.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

### visual_script.dictionary_blocks.Vector2.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

### visual_script.dictionary_blocks.Vector2.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

### visual_script.dictionary_blocks.Vector2.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

### visual_script.dictionary_blocks.Vector2.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector2, arg0: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

### visual_script.dictionary_blocks.Vector2.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

### visual_script.dictionary_blocks.Vector2.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

### visual_script.dictionary_blocks.Vector2.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

### visual_script.dictionary_blocks.Vector2.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "visual_script.dictionary_blocks.Vector2"
}

### visual_script.dictionary_blocks.Vector3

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

### visual_script.dictionary_blocks.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

**Additional Topics:** Store and Purchases

### visual_script.dictionary_blocks.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

**Additional Topics:** Controls and Input

### visual_script.dictionary_blocks.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

**Additional Topics:** Controls and Input

### visual_script.dictionary_blocks.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

**Additional Topics:** Store and Purchases

### visual_script.dictionary_blocks.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "visual_script.dictionary_blocks.Vector3"
}

### visual_script.dictionary_blocks.Vector4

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

### visual_script.dictionary_blocks.Vector4.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector4, arg0: Vector4) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

**Additional Topics:** Store and Purchases

### visual_script.dictionary_blocks.Vector4.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

**Additional Topics:** Controls and Input

### visual_script.dictionary_blocks.Vector4.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

**Additional Topics:** Controls and Input

### visual_script.dictionary_blocks.Vector4.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector4, arg0: Vector4) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

**Additional Topics:** Store and Purchases

### visual_script.dictionary_blocks.Vector4.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.Vector4.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.Vector4.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector4) -> Vector4

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.Vector4.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.Vector4.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.Vector4.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.Vector4.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector4) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.Vector4.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector4) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.Vector4.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector4, arg0: float) -> Vector4

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.Vector4.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector4, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.Vector4.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.Vector4.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector4, arg0: Vector4) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.Vector4.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector4) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.Vector4.w

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.Vector4.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.Vector4.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.Vector4.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "visual_script.dictionary_blocks.Vector4"
}

### visual_script.dictionary_blocks.arrayOf

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.dictionary_blocks.buildStrKeysValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.dictionary_blocks.errorVScript

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (owner, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.dictionary_blocks.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### visual_script.dictionary_blocks.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.long"
}

### visual_script.dictionary_blocks.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.dictionary_blocks.long"
}

## Relationships

- visual_script.dictionary_blocks.VScriptType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.dictionary_blocks.VScriptType - **DECLARES_METHOD** -> visual_script.dictionary_blocks.VScriptType.vs_iconConnected (Runtime class dictionary)
- visual_script.dictionary_blocks.VScriptType - **DECLARES_METHOD** -> visual_script.dictionary_blocks.VScriptType.vs_toString (Runtime class dictionary)
- visual_script.dictionary_blocks.VScriptType - **DECLARES_METHOD** -> visual_script.dictionary_blocks.VScriptType.slotType (Runtime class dictionary)
- visual_script.dictionary_blocks.VScriptType - **DECLARES_METHOD** -> visual_script.dictionary_blocks.VScriptType.vs_equals (Runtime class dictionary)
- visual_script.dictionary_blocks.VScriptType - **DECLARES_METHOD** -> visual_script.dictionary_blocks.VScriptType.vs_name (Runtime class dictionary)
- visual_script.dictionary_blocks.VScriptType - **DECLARES_METHOD** -> visual_script.dictionary_blocks.VScriptType.vs_aspects (Runtime class dictionary)
- visual_script.dictionary_blocks.VScriptType - **DECLARES_METHOD** -> visual_script.dictionary_blocks.VScriptType.vs_fromString (Runtime class dictionary)
- visual_script.dictionary_blocks.VScriptType - **DECLARES_METHOD** -> visual_script.dictionary_blocks.VScriptType.vs_pyType (Runtime class dictionary)
- visual_script.dictionary_blocks.VScriptType - **DECLARES_METHOD** -> visual_script.dictionary_blocks.VScriptType.vs_editor (Runtime class dictionary)
- visual_script.dictionary_blocks.VScriptType - **DECLARES_METHOD** -> visual_script.dictionary_blocks.VScriptType.vs_connectionColor (Runtime class dictionary)
- visual_script.dictionary_blocks.VScriptType - **DECLARES_METHOD** -> visual_script.dictionary_blocks.VScriptType.vs_iconDisconnected (Runtime class dictionary)
- visual_script.dictionary_blocks.IsInDictionary - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.dictionary_blocks.IsInDictionary - **INHERITS** -> visual_script.dictionary_blocks.DictionaryMeta (Runtime class __bases__)
- visual_script.dictionary_blocks.IsInDictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.IsInDictionary.blockAspects (Runtime class dictionary)
- visual_script.dictionary_blocks.IsInDictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.IsInDictionary.captionText (Runtime class dictionary)
- visual_script.dictionary_blocks.IsInDictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.IsInDictionary.initParams (Runtime class dictionary)
- visual_script.dictionary_blocks.IsInDictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.IsInDictionary._checkKey (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.preMultiply (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.perspectiveProjection (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.set (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.get (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.applyVector (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.setElement (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.setScale (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.applyToAxis (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.postMultiply (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.lookAt (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.invertOrthonormal (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Matrix.pitch (Runtime property descriptor)
- visual_script.dictionary_blocks.Matrix - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Matrix.translation (Runtime property descriptor)
- visual_script.dictionary_blocks.Matrix - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Matrix.yaw (Runtime property descriptor)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.setRotateY (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.setRotateX (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.setTranslate (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.setRotateZ (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.applyToOrigin (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.orthogonalProjection (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Matrix.scale (Runtime property descriptor)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.applyV4Point (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.getElement (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.setRotateYPR (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Matrix.roll (Runtime property descriptor)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.invert (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Matrix.determinant (Runtime property descriptor)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.setZero (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.applyPoint (Runtime class dictionary)
- visual_script.dictionary_blocks.Matrix - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Matrix.isMirrored (Runtime property descriptor)
- visual_script.dictionary_blocks.Matrix - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Matrix.setIdentity (Runtime class dictionary)
- visual_script.dictionary_blocks.GetFromDictionary - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.dictionary_blocks.GetFromDictionary - **INHERITS** -> visual_script.dictionary_blocks.DictionaryMeta (Runtime class __bases__)
- visual_script.dictionary_blocks.GetFromDictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.GetFromDictionary._getValue (Runtime class dictionary)
- visual_script.dictionary_blocks.GetFromDictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.GetFromDictionary.captionText (Runtime class dictionary)
- visual_script.dictionary_blocks.GetFromDictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.GetFromDictionary._getArrayValue (Runtime class dictionary)
- visual_script.dictionary_blocks.GetFromDictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.GetFromDictionary.initParams (Runtime class dictionary)
- visual_script.dictionary_blocks.GetFromDictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.GetFromDictionary.blockAspects (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- visual_script.dictionary_blocks.Vector2 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector2.set (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector2.flatDistTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Vector2.y (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector2 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector2.tuple (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Vector2.length (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector2 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector2.normalise (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Vector2.lengthSquared (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector2 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector2.distSqrTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector2.distTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Vector2.x (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector2 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector2.angle (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Vector2.isReference (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector2 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector2.cross2D (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector2.getVector (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector2.scale (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector2.setVector (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector2.list (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector2.setPitchYaw (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector2.signedAngle (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector2.flatDistSqrTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector2 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector2.dot (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector3.set (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector3.flatDistTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector3.distTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Vector3.pitch (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector3.distSqrTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector3.cross2D (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector3.scale (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector3.angle (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector3.setVector (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Vector3.yaw (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector3.getVector (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector3.isZero (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Vector3.lengthSquared (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector3.tuple (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector3.normalise (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector3.setPitchYaw (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Vector3.isReference (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Vector3.z (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector3.list (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector3.signedAngle (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector3.flatDistSqrTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Vector3.length (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Vector3.y (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Vector3.x (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector3 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector3.dot (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- visual_script.dictionary_blocks.Vector4 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector4.set (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector4.flatDistTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Vector4.y (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector4 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector4.tuple (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Vector4.length (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector4 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector4.normalise (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Vector4.lengthSquared (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector4 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector4.distSqrTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector4.distTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Vector4.x (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector4 - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Vector4.isReference (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector4 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector4.cross2D (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector4.getVector (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector4.scale (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Vector4.z (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector4 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector4.setVector (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector4.list (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 - **DECLARES_PROPERTY** -> visual_script.dictionary_blocks.Vector4.w (Runtime property descriptor)
- visual_script.dictionary_blocks.Vector4 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector4.setPitchYaw (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector4.flatDistSqrTo (Runtime class dictionary)
- visual_script.dictionary_blocks.Vector4 - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Vector4.dot (Runtime class dictionary)
- visual_script.dictionary_blocks.GetKeysFromDictionary - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.dictionary_blocks.GetKeysFromDictionary - **INHERITS** -> visual_script.dictionary_blocks.DictionaryMeta (Runtime class __bases__)
- visual_script.dictionary_blocks.GetKeysFromDictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.GetKeysFromDictionary.captionText (Runtime class dictionary)
- visual_script.dictionary_blocks.GetKeysFromDictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.GetKeysFromDictionary.blockAspects (Runtime class dictionary)
- visual_script.dictionary_blocks.GetKeysFromDictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.GetKeysFromDictionary._getKeys (Runtime class dictionary)
- visual_script.dictionary_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.dictionary_blocks.EDITOR_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.dictionary_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.dictionary_blocks.Block - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script.dictionary_blocks.Block - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script.dictionary_blocks.Block - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script.dictionary_blocks.Block - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Block.blockId (Runtime class dictionary)
- visual_script.dictionary_blocks.Block - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script.dictionary_blocks.Block - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script.dictionary_blocks.Block - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script.dictionary_blocks.Block - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Block.validate (Runtime class dictionary)
- visual_script.dictionary_blocks.Block - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Block._writeLog (Runtime class dictionary)
- visual_script.dictionary_blocks.Block - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script.dictionary_blocks.Block - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Block.planName (Runtime class dictionary)
- visual_script.dictionary_blocks.Block - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script.dictionary_blocks.Block - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Block._getSlots (Runtime class dictionary)
- visual_script.dictionary_blocks.Block - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script.dictionary_blocks.Block - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script.dictionary_blocks.Block - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Block.captionText (Runtime class dictionary)
- visual_script.dictionary_blocks.DictionaryMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script.dictionary_blocks.DictionaryMeta - **DECLARES_METHOD** -> visual_script.dictionary_blocks.DictionaryMeta.blockCategory (Runtime class dictionary)
- visual_script.dictionary_blocks.DictionaryMeta - **DECLARES_METHOD** -> visual_script.dictionary_blocks.DictionaryMeta.blockColor (Runtime class dictionary)
- visual_script.dictionary_blocks.DictionaryMeta - **DECLARES_METHOD** -> visual_script.dictionary_blocks.DictionaryMeta.blockIcon (Runtime class dictionary)
- visual_script.dictionary_blocks.RemoveFromDictionary - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.dictionary_blocks.RemoveFromDictionary - **INHERITS** -> visual_script.dictionary_blocks.DictionaryMeta (Runtime class __bases__)
- visual_script.dictionary_blocks.RemoveFromDictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.RemoveFromDictionary.blockAspects (Runtime class dictionary)
- visual_script.dictionary_blocks.RemoveFromDictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.RemoveFromDictionary._executeValue (Runtime class dictionary)
- visual_script.dictionary_blocks.RemoveFromDictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.RemoveFromDictionary.captionText (Runtime class dictionary)
- visual_script.dictionary_blocks.RemoveFromDictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.RemoveFromDictionary.initParams (Runtime class dictionary)
- visual_script.dictionary_blocks.RemoveFromDictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.RemoveFromDictionary._executeArray (Runtime class dictionary)
- visual_script.dictionary_blocks.Dictionary - **INHERITS** -> visual_script.type.VScriptType (Runtime class __bases__)
- visual_script.dictionary_blocks.Dictionary - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- visual_script.dictionary_blocks.Dictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Dictionary.vs_fromString (Runtime class dictionary)
- visual_script.dictionary_blocks.Dictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Dictionary.vs_toString (Runtime class dictionary)
- visual_script.dictionary_blocks.Dictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Dictionary.vs_connectionColor (Runtime class dictionary)
- visual_script.dictionary_blocks.Dictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Dictionary.vs_aspects (Runtime class dictionary)
- visual_script.dictionary_blocks - **IMPORTS** -> py2to3.compat.base64compat (Runtime module namespace reference)
- visual_script.dictionary_blocks.InitParam - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.dictionary_blocks.AddToDictionary - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.dictionary_blocks.AddToDictionary - **INHERITS** -> visual_script.dictionary_blocks.DictionaryMeta (Runtime class __bases__)
- visual_script.dictionary_blocks.AddToDictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.AddToDictionary.blockAspects (Runtime class dictionary)
- visual_script.dictionary_blocks.AddToDictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.AddToDictionary.captionText (Runtime class dictionary)
- visual_script.dictionary_blocks.AddToDictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.AddToDictionary._exec (Runtime class dictionary)
- visual_script.dictionary_blocks.AddToDictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.AddToDictionary.initParams (Runtime class dictionary)
- visual_script.dictionary_blocks.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.dictionary_blocks.long - **DECLARES_METHOD** -> visual_script.dictionary_blocks.long.conjugate (Runtime class dictionary)
- visual_script.dictionary_blocks.long - **DECLARES_METHOD** -> visual_script.dictionary_blocks.long.bit_length (Runtime class dictionary)
- visual_script.dictionary_blocks - **IMPORTS** -> weakref (Runtime module namespace reference)
- visual_script.dictionary_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.dictionary_blocks.Meta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.dictionary_blocks.Meta - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script.dictionary_blocks.Meta - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Meta.blockName (Runtime class dictionary)
- visual_script.dictionary_blocks.Meta - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script.dictionary_blocks.Meta - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script.dictionary_blocks.Meta - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Meta.mode (Runtime class dictionary)
- visual_script.dictionary_blocks.Meta - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script.dictionary_blocks.Meta - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script.dictionary_blocks.Meta - **DECLARES_METHOD** -> visual_script.dictionary_blocks.Meta.initParams (Runtime class dictionary)
- visual_script.dictionary_blocks - **IMPORTS** -> typing (Runtime module namespace reference)
- visual_script.dictionary_blocks.EmptyDictionary - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script.dictionary_blocks.EmptyDictionary - **INHERITS** -> visual_script.dictionary_blocks.DictionaryMeta (Runtime class __bases__)
- visual_script.dictionary_blocks.EmptyDictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.EmptyDictionary._get (Runtime class dictionary)
- visual_script.dictionary_blocks.EmptyDictionary - **DECLARES_METHOD** -> visual_script.dictionary_blocks.EmptyDictionary.blockAspects (Runtime class dictionary)
- visual_script.dictionary_blocks - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)