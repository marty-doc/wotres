# grinch.cgf.grinch_sonar_reveal_system

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.cgf.grinch_sonar_reveal_system
- **Objects:** 37
- **Updated:** 2026-12-02 11:00:10

## Objects

### grinch.cgf.grinch_sonar_reveal_system

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/cgf/grinch_sonar_reveal_system.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CGF", 
    "DEFAULT_PREFAB_POSITION", 
    "ExpirableGrinchSonarRevealed", 
    "GrinchSonarRevealEffectSystem", 
    "SONAR_REVEAL_PREFAB", 
    "STEALTH_REVEALED", 
    "TYPE_CHECKING", 
    "Vector3", 
    "absolute_import", 
    "getDerivedUUID", 
    "getVehicleFromGO"
  ]
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.ExpirableGrinchSonarRevealed

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "dynComponentName", 
    "editorTitle", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "grinch.cgf.components.ExpirableBase"
  ]
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.GrinchSonarRevealEffectSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Activated", 
    "Reactions", 
    "Removed", 
    "_onComponentAdded", 
    "_onComponentRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Visual Effects, Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.GrinchSonarRevealEffectSystem._onComponentAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirableGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.GrinchSonarRevealEffectSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.GrinchSonarRevealEffectSystem._onComponentRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirableGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.GrinchSonarRevealEffectSystem"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface, Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.GrinchSonarRevealEffectSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.GrinchSonarRevealEffectSystem"
}

**Additional Topics:** Visual Effects, Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.SONAR_REVEAL_PREFAB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

content/CGFPrefabs/grinch/abilities/stealth_sonar_popout.prefab

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.STEALTH_REVEALED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

stealth_revealed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3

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

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Platform and System Integration, Store and Purchases

### grinch.cgf.grinch_sonar_reveal_system.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Controls and Input, Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Controls and Input, Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Platform and System Integration, Store and Purchases

### grinch.cgf.grinch_sonar_reveal_system.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.grinch_sonar_reveal_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.getDerivedUUID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (baseUUID, name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.grinch_sonar_reveal_system.getVehicleFromGO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID, gameObject)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicles

## Relationships

- grinch.cgf.grinch_sonar_reveal_system.GrinchSonarRevealEffectSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.grinch_sonar_reveal_system.GrinchSonarRevealEffectSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sonar_reveal_system.GrinchSonarRevealEffectSystem._onComponentAdded (Runtime class dictionary)
- grinch.cgf.grinch_sonar_reveal_system.GrinchSonarRevealEffectSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sonar_reveal_system.GrinchSonarRevealEffectSystem._onComponentRemoved (Runtime class dictionary)
- grinch.cgf.grinch_sonar_reveal_system.GrinchSonarRevealEffectSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sonar_reveal_system.GrinchSonarRevealEffectSystem.update (Runtime class dictionary)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_METHOD** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.set (Runtime class dictionary)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_METHOD** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.flatDistTo (Runtime class dictionary)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_METHOD** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.distTo (Runtime class dictionary)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_PROPERTY** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.pitch (Runtime property descriptor)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_METHOD** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.distSqrTo (Runtime class dictionary)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_METHOD** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.cross2D (Runtime class dictionary)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_METHOD** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.scale (Runtime class dictionary)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_METHOD** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.angle (Runtime class dictionary)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_METHOD** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.setVector (Runtime class dictionary)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_PROPERTY** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.yaw (Runtime property descriptor)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_METHOD** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.getVector (Runtime class dictionary)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_METHOD** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.isZero (Runtime class dictionary)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_PROPERTY** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.lengthSquared (Runtime property descriptor)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_METHOD** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.tuple (Runtime class dictionary)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_METHOD** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.normalise (Runtime class dictionary)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_METHOD** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.setPitchYaw (Runtime class dictionary)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_PROPERTY** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.isReference (Runtime property descriptor)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_PROPERTY** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.z (Runtime property descriptor)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_METHOD** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.list (Runtime class dictionary)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_METHOD** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.signedAngle (Runtime class dictionary)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_METHOD** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.flatDistSqrTo (Runtime class dictionary)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_PROPERTY** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.length (Runtime property descriptor)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_PROPERTY** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.y (Runtime property descriptor)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_PROPERTY** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.x (Runtime property descriptor)
- grinch.cgf.grinch_sonar_reveal_system.Vector3 - **DECLARES_METHOD** -> grinch.cgf.grinch_sonar_reveal_system.Vector3.dot (Runtime class dictionary)
- grinch.cgf.grinch_sonar_reveal_system.ExpirableGrinchSonarRevealed - **INHERITS** -> grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.grinch_sonar_reveal_system - **IMPORTS** -> CGF (Runtime module namespace reference)