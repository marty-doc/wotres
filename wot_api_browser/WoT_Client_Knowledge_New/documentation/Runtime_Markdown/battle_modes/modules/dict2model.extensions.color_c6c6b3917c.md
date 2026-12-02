# dict2model.extensions.color

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/dict2model.extensions.color
- **Objects:** 37
- **Updated:** 2026-12-02 10:58:50

## Objects

### dict2model.extensions.color

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dict2model/extensions/color.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ColorModel", 
    "Float", 
    "HexColorCode", 
    "Schema", 
    "Vector4", 
    "absolute_import", 
    "colorSchema", 
    "models", 
    "validate"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.ColorModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ColorModel__blue", 
    "_ColorModel__green", 
    "_ColorModel__red", 
    "_reprArgs", 
    "alpha", 
    "blue", 
    "code", 
    "green", 
    "red", 
    "toFloats"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.ColorModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.extensions.color.ColorModel"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.ColorModel.blue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dict2model.extensions.color.ColorModel"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.ColorModel.green

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dict2model.extensions.color.ColorModel"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.ColorModel.red

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dict2model.extensions.color.ColorModel"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.ColorModel.toFloats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.extensions.color.ColorModel"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Float

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "numberType"
  ], 
  "bases": [
    "dict2model.fields.Number"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Float.numberType

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

float(x) -> floating point number

Convert a string or number to a floating point number, if possible.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.extensions.color.Float"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.HexColorCode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "COLOR_CODE_RE"
  ], 
  "bases": [
    "dict2model.fields.String"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Schema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkUnknown", 
    "_deserialize", 
    "_deserializedValidators", 
    "_fields", 
    "_modelClass", 
    "_serialize", 
    "_serializedValidators", 
    "deserialize", 
    "serialize"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Schema._deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.extensions.color.Schema"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Schema._serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.extensions.color.Schema"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Schema.deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.extensions.color.Schema"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Schema.serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.extensions.color.Schema"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Vector4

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

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Vector4.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector4, arg0: Vector4) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.extensions.color.Vector4"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### dict2model.extensions.color.Vector4.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.extensions.color.Vector4"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### dict2model.extensions.color.Vector4.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.extensions.color.Vector4"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### dict2model.extensions.color.Vector4.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector4, arg0: Vector4) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.extensions.color.Vector4"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### dict2model.extensions.color.Vector4.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.extensions.color.Vector4"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Vector4.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.extensions.color.Vector4"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Vector4.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector4) -> Vector4

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.extensions.color.Vector4"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Vector4.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dict2model.extensions.color.Vector4"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Vector4.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dict2model.extensions.color.Vector4"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Vector4.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dict2model.extensions.color.Vector4"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Vector4.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector4) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.extensions.color.Vector4"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Vector4.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector4) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.extensions.color.Vector4"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Vector4.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector4, arg0: float) -> Vector4

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.extensions.color.Vector4"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Vector4.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector4, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.extensions.color.Vector4"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Vector4.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.extensions.color.Vector4"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Vector4.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector4, arg0: Vector4) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.extensions.color.Vector4"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Vector4.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector4) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.extensions.color.Vector4"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Vector4.w

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "dict2model.extensions.color.Vector4"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Vector4.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "dict2model.extensions.color.Vector4"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Vector4.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "dict2model.extensions.color.Vector4"
}

**Additional Topics:** Equipment and Consumables

### dict2model.extensions.color.Vector4.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "dict2model.extensions.color.Vector4"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- dict2model.extensions.color.Float - **INHERITS** -> dict2model.fields.Number (Runtime class __bases__)
- dict2model.extensions.color.Float - **DECLARES_METHOD** -> dict2model.extensions.color.Float.numberType (Runtime class dictionary)
- dict2model.extensions.color.ColorModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- dict2model.extensions.color.ColorModel - **DECLARES_PROPERTY** -> dict2model.extensions.color.ColorModel.blue (Runtime property descriptor)
- dict2model.extensions.color.ColorModel - **DECLARES_METHOD** -> dict2model.extensions.color.ColorModel._reprArgs (Runtime class dictionary)
- dict2model.extensions.color.ColorModel - **DECLARES_PROPERTY** -> dict2model.extensions.color.ColorModel.green (Runtime property descriptor)
- dict2model.extensions.color.ColorModel - **DECLARES_METHOD** -> dict2model.extensions.color.ColorModel.toFloats (Runtime class dictionary)
- dict2model.extensions.color.ColorModel - **DECLARES_PROPERTY** -> dict2model.extensions.color.ColorModel.red (Runtime property descriptor)
- dict2model.extensions.color - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- dict2model.extensions.color.HexColorCode - **INHERITS** -> dict2model.fields.String (Runtime class __bases__)
- dict2model.extensions.color.Vector4 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- dict2model.extensions.color.Vector4 - **DECLARES_METHOD** -> dict2model.extensions.color.Vector4.set (Runtime class dictionary)
- dict2model.extensions.color.Vector4 - **DECLARES_METHOD** -> dict2model.extensions.color.Vector4.flatDistTo (Runtime class dictionary)
- dict2model.extensions.color.Vector4 - **DECLARES_PROPERTY** -> dict2model.extensions.color.Vector4.y (Runtime property descriptor)
- dict2model.extensions.color.Vector4 - **DECLARES_METHOD** -> dict2model.extensions.color.Vector4.tuple (Runtime class dictionary)
- dict2model.extensions.color.Vector4 - **DECLARES_PROPERTY** -> dict2model.extensions.color.Vector4.length (Runtime property descriptor)
- dict2model.extensions.color.Vector4 - **DECLARES_METHOD** -> dict2model.extensions.color.Vector4.normalise (Runtime class dictionary)
- dict2model.extensions.color.Vector4 - **DECLARES_PROPERTY** -> dict2model.extensions.color.Vector4.lengthSquared (Runtime property descriptor)
- dict2model.extensions.color.Vector4 - **DECLARES_METHOD** -> dict2model.extensions.color.Vector4.distSqrTo (Runtime class dictionary)
- dict2model.extensions.color.Vector4 - **DECLARES_METHOD** -> dict2model.extensions.color.Vector4.distTo (Runtime class dictionary)
- dict2model.extensions.color.Vector4 - **DECLARES_PROPERTY** -> dict2model.extensions.color.Vector4.x (Runtime property descriptor)
- dict2model.extensions.color.Vector4 - **DECLARES_PROPERTY** -> dict2model.extensions.color.Vector4.isReference (Runtime property descriptor)
- dict2model.extensions.color.Vector4 - **DECLARES_METHOD** -> dict2model.extensions.color.Vector4.cross2D (Runtime class dictionary)
- dict2model.extensions.color.Vector4 - **DECLARES_METHOD** -> dict2model.extensions.color.Vector4.getVector (Runtime class dictionary)
- dict2model.extensions.color.Vector4 - **DECLARES_METHOD** -> dict2model.extensions.color.Vector4.scale (Runtime class dictionary)
- dict2model.extensions.color.Vector4 - **DECLARES_PROPERTY** -> dict2model.extensions.color.Vector4.z (Runtime property descriptor)
- dict2model.extensions.color.Vector4 - **DECLARES_METHOD** -> dict2model.extensions.color.Vector4.setVector (Runtime class dictionary)
- dict2model.extensions.color.Vector4 - **DECLARES_METHOD** -> dict2model.extensions.color.Vector4.list (Runtime class dictionary)
- dict2model.extensions.color.Vector4 - **DECLARES_PROPERTY** -> dict2model.extensions.color.Vector4.w (Runtime property descriptor)
- dict2model.extensions.color.Vector4 - **DECLARES_METHOD** -> dict2model.extensions.color.Vector4.setPitchYaw (Runtime class dictionary)
- dict2model.extensions.color.Vector4 - **DECLARES_METHOD** -> dict2model.extensions.color.Vector4.flatDistSqrTo (Runtime class dictionary)
- dict2model.extensions.color.Vector4 - **DECLARES_METHOD** -> dict2model.extensions.color.Vector4.dot (Runtime class dictionary)
- dict2model.extensions.color - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- dict2model.extensions.color.Schema - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- dict2model.extensions.color.Schema - **DECLARES_METHOD** -> dict2model.extensions.color.Schema.deserialize (Runtime class dictionary)
- dict2model.extensions.color.Schema - **DECLARES_METHOD** -> dict2model.extensions.color.Schema.serialize (Runtime class dictionary)
- dict2model.extensions.color.Schema - **DECLARES_METHOD** -> dict2model.extensions.color.Schema._deserialize (Runtime class dictionary)
- dict2model.extensions.color.Schema - **DECLARES_METHOD** -> dict2model.extensions.color.Schema._serialize (Runtime class dictionary)