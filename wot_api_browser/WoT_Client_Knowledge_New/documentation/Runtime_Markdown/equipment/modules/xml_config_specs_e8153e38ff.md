# xml_config_specs

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/xml_config_specs
- **Objects:** 97
- **Updated:** 2026-12-02 11:23:51

## Objects

### xml_config_specs

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/xml_config_specs.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BoolParam", 
    "DictParam", 
    "EnumParam", 
    "FloatParam", 
    "IParam", 
    "IntParam", 
    "JsonParam", 
    "ListParam", 
    "ObjParam", 
    "SimpleParam", 
    "StrParam", 
    "TYPE_CHECKING", 
    "Vector2", 
    "Vector2Param", 
    "Vector3", 
    "Vector3Param", 
    "Vector4", 
    "Vector4Param", 
    "absolute_import", 
    "json"
  ]
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.BoolParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.DictParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_DEFAULT", 
    "_read"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.DictParam._read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.DictParam"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.EnumParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_read"
  ], 
  "bases": [
    "xml_config_specs.StrParam"
  ]
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.EnumParam._read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.EnumParam"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.FloatParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.IParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "read"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.IParam.read

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.IParam"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.IntParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.JsonParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_read"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.JsonParam._read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.JsonParam"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.ListParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_DEFAULT", 
    "_read"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.ListParam._read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.ListParam"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.ObjParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Obj", 
    "_DEFAULT", 
    "_read"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.ObjParam.Obj

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.ObjParam"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.ObjParam._read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.ObjParam"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.SimpleParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD", 
    "_read", 
    "default", 
    "name", 
    "read"
  ], 
  "bases": [
    "xml_config_specs.IParam"
  ]
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.SimpleParam._read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.SimpleParam"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.SimpleParam.default

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.SimpleParam"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.SimpleParam.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.SimpleParam"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.SimpleParam.read

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.SimpleParam"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.StrParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector2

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

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector2.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector2"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector2.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector2"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### xml_config_specs.Vector2.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector2"
}

**Additional Topics:** Controls and Input, Resources and Configuration

### xml_config_specs.Vector2.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector2"
}

**Additional Topics:** Controls and Input, Resources and Configuration

### xml_config_specs.Vector2.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector2"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### xml_config_specs.Vector2.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector2"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector2.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector2"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector2.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector2) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector2"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector2.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.Vector2"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector2.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.Vector2"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector2.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.Vector2"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector2.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector2"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector2.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector2"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector2.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector2"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector2.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector2"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector2.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector2"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector2.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector2, arg0: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector2"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector2.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector2"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector2.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector2"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector2.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "xml_config_specs.Vector2"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector2.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "xml_config_specs.Vector2"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector2Param

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector3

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

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### xml_config_specs.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Controls and Input, Resources and Configuration

### xml_config_specs.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Controls and Input, Resources and Configuration

### xml_config_specs.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### xml_config_specs.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "xml_config_specs.Vector3"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector3Param

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector4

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

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector4.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector4, arg0: Vector4) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector4"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### xml_config_specs.Vector4.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector4"
}

**Additional Topics:** Controls and Input, Resources and Configuration

### xml_config_specs.Vector4.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector4"
}

**Additional Topics:** Controls and Input, Resources and Configuration

### xml_config_specs.Vector4.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector4, arg0: Vector4) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector4"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### xml_config_specs.Vector4.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector4"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector4.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector4"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector4.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector4) -> Vector4

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector4"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector4.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.Vector4"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector4.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.Vector4"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector4.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.Vector4"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector4.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector4) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector4"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector4.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector4) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector4"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector4.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector4, arg0: float) -> Vector4

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector4"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector4.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector4, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector4"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector4.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector4"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector4.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector4, arg0: Vector4) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector4"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector4.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector4) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "xml_config_specs.Vector4"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector4.w

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "xml_config_specs.Vector4"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector4.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "xml_config_specs.Vector4"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector4.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "xml_config_specs.Vector4"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector4.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "xml_config_specs.Vector4"
}

**Additional Topics:** Resources and Configuration

### xml_config_specs.Vector4Param

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

**Additional Topics:** Resources and Configuration

## Relationships

- xml_config_specs.Vector4Param - **INHERITS** -> xml_config_specs.SimpleParam (Runtime class __bases__)
- xml_config_specs.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- xml_config_specs.Vector3 - **DECLARES_METHOD** -> xml_config_specs.Vector3.set (Runtime class dictionary)
- xml_config_specs.Vector3 - **DECLARES_METHOD** -> xml_config_specs.Vector3.flatDistTo (Runtime class dictionary)
- xml_config_specs.Vector3 - **DECLARES_METHOD** -> xml_config_specs.Vector3.distTo (Runtime class dictionary)
- xml_config_specs.Vector3 - **DECLARES_PROPERTY** -> xml_config_specs.Vector3.pitch (Runtime property descriptor)
- xml_config_specs.Vector3 - **DECLARES_METHOD** -> xml_config_specs.Vector3.distSqrTo (Runtime class dictionary)
- xml_config_specs.Vector3 - **DECLARES_METHOD** -> xml_config_specs.Vector3.cross2D (Runtime class dictionary)
- xml_config_specs.Vector3 - **DECLARES_METHOD** -> xml_config_specs.Vector3.scale (Runtime class dictionary)
- xml_config_specs.Vector3 - **DECLARES_METHOD** -> xml_config_specs.Vector3.angle (Runtime class dictionary)
- xml_config_specs.Vector3 - **DECLARES_METHOD** -> xml_config_specs.Vector3.setVector (Runtime class dictionary)
- xml_config_specs.Vector3 - **DECLARES_PROPERTY** -> xml_config_specs.Vector3.yaw (Runtime property descriptor)
- xml_config_specs.Vector3 - **DECLARES_METHOD** -> xml_config_specs.Vector3.getVector (Runtime class dictionary)
- xml_config_specs.Vector3 - **DECLARES_METHOD** -> xml_config_specs.Vector3.isZero (Runtime class dictionary)
- xml_config_specs.Vector3 - **DECLARES_PROPERTY** -> xml_config_specs.Vector3.lengthSquared (Runtime property descriptor)
- xml_config_specs.Vector3 - **DECLARES_METHOD** -> xml_config_specs.Vector3.tuple (Runtime class dictionary)
- xml_config_specs.Vector3 - **DECLARES_METHOD** -> xml_config_specs.Vector3.normalise (Runtime class dictionary)
- xml_config_specs.Vector3 - **DECLARES_METHOD** -> xml_config_specs.Vector3.setPitchYaw (Runtime class dictionary)
- xml_config_specs.Vector3 - **DECLARES_PROPERTY** -> xml_config_specs.Vector3.isReference (Runtime property descriptor)
- xml_config_specs.Vector3 - **DECLARES_PROPERTY** -> xml_config_specs.Vector3.z (Runtime property descriptor)
- xml_config_specs.Vector3 - **DECLARES_METHOD** -> xml_config_specs.Vector3.list (Runtime class dictionary)
- xml_config_specs.Vector3 - **DECLARES_METHOD** -> xml_config_specs.Vector3.signedAngle (Runtime class dictionary)
- xml_config_specs.Vector3 - **DECLARES_METHOD** -> xml_config_specs.Vector3.flatDistSqrTo (Runtime class dictionary)
- xml_config_specs.Vector3 - **DECLARES_PROPERTY** -> xml_config_specs.Vector3.length (Runtime property descriptor)
- xml_config_specs.Vector3 - **DECLARES_PROPERTY** -> xml_config_specs.Vector3.y (Runtime property descriptor)
- xml_config_specs.Vector3 - **DECLARES_PROPERTY** -> xml_config_specs.Vector3.x (Runtime property descriptor)
- xml_config_specs.Vector3 - **DECLARES_METHOD** -> xml_config_specs.Vector3.dot (Runtime class dictionary)
- xml_config_specs.Vector4 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- xml_config_specs.Vector4 - **DECLARES_METHOD** -> xml_config_specs.Vector4.set (Runtime class dictionary)
- xml_config_specs.Vector4 - **DECLARES_METHOD** -> xml_config_specs.Vector4.flatDistTo (Runtime class dictionary)
- xml_config_specs.Vector4 - **DECLARES_PROPERTY** -> xml_config_specs.Vector4.y (Runtime property descriptor)
- xml_config_specs.Vector4 - **DECLARES_METHOD** -> xml_config_specs.Vector4.tuple (Runtime class dictionary)
- xml_config_specs.Vector4 - **DECLARES_PROPERTY** -> xml_config_specs.Vector4.length (Runtime property descriptor)
- xml_config_specs.Vector4 - **DECLARES_METHOD** -> xml_config_specs.Vector4.normalise (Runtime class dictionary)
- xml_config_specs.Vector4 - **DECLARES_PROPERTY** -> xml_config_specs.Vector4.lengthSquared (Runtime property descriptor)
- xml_config_specs.Vector4 - **DECLARES_METHOD** -> xml_config_specs.Vector4.distSqrTo (Runtime class dictionary)
- xml_config_specs.Vector4 - **DECLARES_METHOD** -> xml_config_specs.Vector4.distTo (Runtime class dictionary)
- xml_config_specs.Vector4 - **DECLARES_PROPERTY** -> xml_config_specs.Vector4.x (Runtime property descriptor)
- xml_config_specs.Vector4 - **DECLARES_PROPERTY** -> xml_config_specs.Vector4.isReference (Runtime property descriptor)
- xml_config_specs.Vector4 - **DECLARES_METHOD** -> xml_config_specs.Vector4.cross2D (Runtime class dictionary)
- xml_config_specs.Vector4 - **DECLARES_METHOD** -> xml_config_specs.Vector4.getVector (Runtime class dictionary)
- xml_config_specs.Vector4 - **DECLARES_METHOD** -> xml_config_specs.Vector4.scale (Runtime class dictionary)
- xml_config_specs.Vector4 - **DECLARES_PROPERTY** -> xml_config_specs.Vector4.z (Runtime property descriptor)
- xml_config_specs.Vector4 - **DECLARES_METHOD** -> xml_config_specs.Vector4.setVector (Runtime class dictionary)
- xml_config_specs.Vector4 - **DECLARES_METHOD** -> xml_config_specs.Vector4.list (Runtime class dictionary)
- xml_config_specs.Vector4 - **DECLARES_PROPERTY** -> xml_config_specs.Vector4.w (Runtime property descriptor)
- xml_config_specs.Vector4 - **DECLARES_METHOD** -> xml_config_specs.Vector4.setPitchYaw (Runtime class dictionary)
- xml_config_specs.Vector4 - **DECLARES_METHOD** -> xml_config_specs.Vector4.flatDistSqrTo (Runtime class dictionary)
- xml_config_specs.Vector4 - **DECLARES_METHOD** -> xml_config_specs.Vector4.dot (Runtime class dictionary)
- xml_config_specs.IParam - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- xml_config_specs.IParam - **DECLARES_METHOD** -> xml_config_specs.IParam.read (Runtime class dictionary)
- xml_config_specs.EnumParam - **INHERITS** -> xml_config_specs.StrParam (Runtime class __bases__)
- xml_config_specs.EnumParam - **DECLARES_METHOD** -> xml_config_specs.EnumParam._read (Runtime class dictionary)
- xml_config_specs.ListParam - **INHERITS** -> xml_config_specs.SimpleParam (Runtime class __bases__)
- xml_config_specs.ListParam - **DECLARES_METHOD** -> xml_config_specs.ListParam._read (Runtime class dictionary)
- xml_config_specs.Vector2 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- xml_config_specs.Vector2 - **DECLARES_METHOD** -> xml_config_specs.Vector2.set (Runtime class dictionary)
- xml_config_specs.Vector2 - **DECLARES_METHOD** -> xml_config_specs.Vector2.flatDistTo (Runtime class dictionary)
- xml_config_specs.Vector2 - **DECLARES_PROPERTY** -> xml_config_specs.Vector2.y (Runtime property descriptor)
- xml_config_specs.Vector2 - **DECLARES_METHOD** -> xml_config_specs.Vector2.tuple (Runtime class dictionary)
- xml_config_specs.Vector2 - **DECLARES_PROPERTY** -> xml_config_specs.Vector2.length (Runtime property descriptor)
- xml_config_specs.Vector2 - **DECLARES_METHOD** -> xml_config_specs.Vector2.normalise (Runtime class dictionary)
- xml_config_specs.Vector2 - **DECLARES_PROPERTY** -> xml_config_specs.Vector2.lengthSquared (Runtime property descriptor)
- xml_config_specs.Vector2 - **DECLARES_METHOD** -> xml_config_specs.Vector2.distSqrTo (Runtime class dictionary)
- xml_config_specs.Vector2 - **DECLARES_METHOD** -> xml_config_specs.Vector2.distTo (Runtime class dictionary)
- xml_config_specs.Vector2 - **DECLARES_PROPERTY** -> xml_config_specs.Vector2.x (Runtime property descriptor)
- xml_config_specs.Vector2 - **DECLARES_METHOD** -> xml_config_specs.Vector2.angle (Runtime class dictionary)
- xml_config_specs.Vector2 - **DECLARES_PROPERTY** -> xml_config_specs.Vector2.isReference (Runtime property descriptor)
- xml_config_specs.Vector2 - **DECLARES_METHOD** -> xml_config_specs.Vector2.cross2D (Runtime class dictionary)
- xml_config_specs.Vector2 - **DECLARES_METHOD** -> xml_config_specs.Vector2.getVector (Runtime class dictionary)
- xml_config_specs.Vector2 - **DECLARES_METHOD** -> xml_config_specs.Vector2.scale (Runtime class dictionary)
- xml_config_specs.Vector2 - **DECLARES_METHOD** -> xml_config_specs.Vector2.setVector (Runtime class dictionary)
- xml_config_specs.Vector2 - **DECLARES_METHOD** -> xml_config_specs.Vector2.list (Runtime class dictionary)
- xml_config_specs.Vector2 - **DECLARES_METHOD** -> xml_config_specs.Vector2.setPitchYaw (Runtime class dictionary)
- xml_config_specs.Vector2 - **DECLARES_METHOD** -> xml_config_specs.Vector2.signedAngle (Runtime class dictionary)
- xml_config_specs.Vector2 - **DECLARES_METHOD** -> xml_config_specs.Vector2.flatDistSqrTo (Runtime class dictionary)
- xml_config_specs.Vector2 - **DECLARES_METHOD** -> xml_config_specs.Vector2.dot (Runtime class dictionary)
- xml_config_specs.IntParam - **INHERITS** -> xml_config_specs.SimpleParam (Runtime class __bases__)
- xml_config_specs.JsonParam - **INHERITS** -> xml_config_specs.SimpleParam (Runtime class __bases__)
- xml_config_specs.JsonParam - **DECLARES_METHOD** -> xml_config_specs.JsonParam._read (Runtime class dictionary)
- xml_config_specs.Vector3Param - **INHERITS** -> xml_config_specs.SimpleParam (Runtime class __bases__)
- xml_config_specs.StrParam - **INHERITS** -> xml_config_specs.SimpleParam (Runtime class __bases__)
- xml_config_specs.BoolParam - **INHERITS** -> xml_config_specs.SimpleParam (Runtime class __bases__)
- xml_config_specs.Vector2Param - **INHERITS** -> xml_config_specs.SimpleParam (Runtime class __bases__)
- xml_config_specs.SimpleParam - **INHERITS** -> xml_config_specs.IParam (Runtime class __bases__)
- xml_config_specs.SimpleParam - **DECLARES_PROPERTY** -> xml_config_specs.SimpleParam.name (Runtime property descriptor)
- xml_config_specs.SimpleParam - **DECLARES_METHOD** -> xml_config_specs.SimpleParam.read (Runtime class dictionary)
- xml_config_specs.SimpleParam - **DECLARES_METHOD** -> xml_config_specs.SimpleParam._read (Runtime class dictionary)
- xml_config_specs.SimpleParam - **DECLARES_PROPERTY** -> xml_config_specs.SimpleParam.default (Runtime property descriptor)
- xml_config_specs.FloatParam - **INHERITS** -> xml_config_specs.SimpleParam (Runtime class __bases__)
- xml_config_specs.DictParam - **INHERITS** -> xml_config_specs.SimpleParam (Runtime class __bases__)
- xml_config_specs.DictParam - **DECLARES_METHOD** -> xml_config_specs.DictParam._read (Runtime class dictionary)
- xml_config_specs.ObjParam - **INHERITS** -> xml_config_specs.SimpleParam (Runtime class __bases__)
- xml_config_specs.ObjParam - **DECLARES_METHOD** -> xml_config_specs.ObjParam.Obj (Runtime class dictionary)
- xml_config_specs.ObjParam - **DECLARES_METHOD** -> xml_config_specs.ObjParam._read (Runtime class dictionary)
- xml_config_specs - **IMPORTS** -> json (Runtime module namespace reference)