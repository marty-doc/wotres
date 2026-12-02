# gui.hangar_config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.hangar_config
- **Objects:** 34
- **Updated:** 2026-12-02 11:05:57

## Objects

### gui.hangar_config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/hangar_config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "HangarConfig", 
    "Vector3", 
    "absolute_import", 
    "component_constants", 
    "math"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.HangarConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "camCapsuleGunScale", 
    "camCapsuleScale", 
    "camMinDistVehicleHullLengthK", 
    "cameraName", 
    "cfg", 
    "emblemsAlphaDamaged", 
    "emblemsAlphaUndamaged", 
    "get", 
    "loadConfig", 
    "loadConfigValue", 
    "loadCustomizationConfig", 
    "loadDefaultHangarConfig", 
    "loadSecondaryConfig", 
    "pivotTransform", 
    "shadowDefaultTextureName", 
    "shadowDeferredYOffset", 
    "shadowEmptyTextureName", 
    "shadowForwardYOffset", 
    "shadowLightDir", 
    "shadowModelName", 
    "translation", 
    "vStartAngles", 
    "vStartPos", 
    "vehicleGunPitch", 
    "vehicleTurretYaw"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.HangarConfig.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_config.HangarConfig"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.HangarConfig.loadConfig

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_config.HangarConfig"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.HangarConfig.loadConfigValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_config.HangarConfig"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.HangarConfig.loadCustomizationConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_config.HangarConfig"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, User Interface, Resources and Configuration

### gui.hangar_config.HangarConfig.loadDefaultHangarConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xml, hangarPathKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_config.HangarConfig"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.HangarConfig.loadSecondaryConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_config.HangarConfig"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.Vector3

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

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, Store and Purchases

### gui.hangar_config.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Controls and Input, Resources and Configuration

### gui.hangar_config.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Controls and Input, Resources and Configuration

### gui.hangar_config.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, Store and Purchases

### gui.hangar_config.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_config.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.hangar_config.Vector3"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

## Relationships

- gui.hangar_config - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)
- gui.hangar_config.HangarConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_config.HangarConfig - **DECLARES_METHOD** -> gui.hangar_config.HangarConfig.loadSecondaryConfig (Runtime class dictionary)
- gui.hangar_config.HangarConfig - **DECLARES_METHOD** -> gui.hangar_config.HangarConfig.get (Runtime class dictionary)
- gui.hangar_config.HangarConfig - **DECLARES_METHOD** -> gui.hangar_config.HangarConfig.loadConfigValue (Runtime class dictionary)
- gui.hangar_config.HangarConfig - **DECLARES_METHOD** -> gui.hangar_config.HangarConfig.loadDefaultHangarConfig (Runtime class dictionary)
- gui.hangar_config.HangarConfig - **DECLARES_METHOD** -> gui.hangar_config.HangarConfig.loadCustomizationConfig (Runtime class dictionary)
- gui.hangar_config.HangarConfig - **DECLARES_METHOD** -> gui.hangar_config.HangarConfig.loadConfig (Runtime class dictionary)
- gui.hangar_config.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.hangar_config.Vector3 - **DECLARES_METHOD** -> gui.hangar_config.Vector3.set (Runtime class dictionary)
- gui.hangar_config.Vector3 - **DECLARES_METHOD** -> gui.hangar_config.Vector3.flatDistTo (Runtime class dictionary)
- gui.hangar_config.Vector3 - **DECLARES_METHOD** -> gui.hangar_config.Vector3.distTo (Runtime class dictionary)
- gui.hangar_config.Vector3 - **DECLARES_PROPERTY** -> gui.hangar_config.Vector3.pitch (Runtime property descriptor)
- gui.hangar_config.Vector3 - **DECLARES_METHOD** -> gui.hangar_config.Vector3.distSqrTo (Runtime class dictionary)
- gui.hangar_config.Vector3 - **DECLARES_METHOD** -> gui.hangar_config.Vector3.cross2D (Runtime class dictionary)
- gui.hangar_config.Vector3 - **DECLARES_METHOD** -> gui.hangar_config.Vector3.scale (Runtime class dictionary)
- gui.hangar_config.Vector3 - **DECLARES_METHOD** -> gui.hangar_config.Vector3.angle (Runtime class dictionary)
- gui.hangar_config.Vector3 - **DECLARES_METHOD** -> gui.hangar_config.Vector3.setVector (Runtime class dictionary)
- gui.hangar_config.Vector3 - **DECLARES_PROPERTY** -> gui.hangar_config.Vector3.yaw (Runtime property descriptor)
- gui.hangar_config.Vector3 - **DECLARES_METHOD** -> gui.hangar_config.Vector3.getVector (Runtime class dictionary)
- gui.hangar_config.Vector3 - **DECLARES_METHOD** -> gui.hangar_config.Vector3.isZero (Runtime class dictionary)
- gui.hangar_config.Vector3 - **DECLARES_PROPERTY** -> gui.hangar_config.Vector3.lengthSquared (Runtime property descriptor)
- gui.hangar_config.Vector3 - **DECLARES_METHOD** -> gui.hangar_config.Vector3.tuple (Runtime class dictionary)
- gui.hangar_config.Vector3 - **DECLARES_METHOD** -> gui.hangar_config.Vector3.normalise (Runtime class dictionary)
- gui.hangar_config.Vector3 - **DECLARES_METHOD** -> gui.hangar_config.Vector3.setPitchYaw (Runtime class dictionary)
- gui.hangar_config.Vector3 - **DECLARES_PROPERTY** -> gui.hangar_config.Vector3.isReference (Runtime property descriptor)
- gui.hangar_config.Vector3 - **DECLARES_PROPERTY** -> gui.hangar_config.Vector3.z (Runtime property descriptor)
- gui.hangar_config.Vector3 - **DECLARES_METHOD** -> gui.hangar_config.Vector3.list (Runtime class dictionary)
- gui.hangar_config.Vector3 - **DECLARES_METHOD** -> gui.hangar_config.Vector3.signedAngle (Runtime class dictionary)
- gui.hangar_config.Vector3 - **DECLARES_METHOD** -> gui.hangar_config.Vector3.flatDistSqrTo (Runtime class dictionary)
- gui.hangar_config.Vector3 - **DECLARES_PROPERTY** -> gui.hangar_config.Vector3.length (Runtime property descriptor)
- gui.hangar_config.Vector3 - **DECLARES_PROPERTY** -> gui.hangar_config.Vector3.y (Runtime property descriptor)
- gui.hangar_config.Vector3 - **DECLARES_PROPERTY** -> gui.hangar_config.Vector3.x (Runtime property descriptor)
- gui.hangar_config.Vector3 - **DECLARES_METHOD** -> gui.hangar_config.Vector3.dot (Runtime class dictionary)
- gui.hangar_config - **IMPORTS** -> math (Runtime module namespace reference)