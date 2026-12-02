# death_zones_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/death_zones_helpers
- **Objects:** 36
- **Updated:** 2026-12-02 10:58:50

## Objects

### death_zones_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/common/death_zones_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ArenaType", 
    "DEATH_ZONES_STRATEGY", 
    "DEATH_ZONE_IDS", 
    "Vector2", 
    "ZONES_SIZE", 
    "ZONE_STATE", 
    "_getZoneBoundsFromId", 
    "_getZoneIdFromPosition", 
    "absolute_import", 
    "division", 
    "getZoneCenterFromId", 
    "getZoneCenterFromIdFor", 
    "getZoneIdFromPosition", 
    "getZoneIdFromPositionFor", 
    "idxFrom", 
    "lrange", 
    "scale10To", 
    "zoneIdFrom"
  ]
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.DEATH_ZONES_STRATEGY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CENTER_DISTANT_FIRST", 
    "LEFT_RIGHT_RANDOM_CHOICE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.Vector2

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

**Additional Topics:** Maps and Environment

### death_zones_helpers.Vector2.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "death_zones_helpers.Vector2"
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.Vector2.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "death_zones_helpers.Vector2"
}

**Additional Topics:** Maps and Environment, Store and Purchases

### death_zones_helpers.Vector2.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "death_zones_helpers.Vector2"
}

**Additional Topics:** Controls and Input, Maps and Environment

### death_zones_helpers.Vector2.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "death_zones_helpers.Vector2"
}

**Additional Topics:** Controls and Input, Maps and Environment

### death_zones_helpers.Vector2.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "death_zones_helpers.Vector2"
}

**Additional Topics:** Maps and Environment, Store and Purchases

### death_zones_helpers.Vector2.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "death_zones_helpers.Vector2"
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.Vector2.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "death_zones_helpers.Vector2"
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.Vector2.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector2) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "death_zones_helpers.Vector2"
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.Vector2.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "death_zones_helpers.Vector2"
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.Vector2.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "death_zones_helpers.Vector2"
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.Vector2.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "death_zones_helpers.Vector2"
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.Vector2.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "death_zones_helpers.Vector2"
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.Vector2.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "death_zones_helpers.Vector2"
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.Vector2.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "death_zones_helpers.Vector2"
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.Vector2.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "death_zones_helpers.Vector2"
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.Vector2.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "death_zones_helpers.Vector2"
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.Vector2.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector2, arg0: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "death_zones_helpers.Vector2"
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.Vector2.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "death_zones_helpers.Vector2"
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.Vector2.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "death_zones_helpers.Vector2"
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.Vector2.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "death_zones_helpers.Vector2"
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.Vector2.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "death_zones_helpers.Vector2"
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.ZONES_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.ZONE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CRITICAL", 
    "SAVE", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Maps and Environment

### death_zones_helpers._getZoneBoundsFromId

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Maps and Environment

### death_zones_helpers._getZoneIdFromPosition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (lowerLeft, upperRight, position, zoneSize)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.getZoneCenterFromId

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.getZoneCenterFromIdFor

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.getZoneIdFromPosition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaTypeID, position)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.getZoneIdFromPositionFor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (zoneSize, boundbox, position)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.idxFrom

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.lrange

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Maps and Environment, Progression and Economy

### death_zones_helpers.scale10To

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (zoneSize, zoneId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Maps and Environment

### death_zones_helpers.zoneIdFrom

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Maps and Environment

## Relationships

- death_zones_helpers - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- death_zones_helpers.ZONE_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- death_zones_helpers.DEATH_ZONES_STRATEGY - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- death_zones_helpers.Vector2 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- death_zones_helpers.Vector2 - **DECLARES_METHOD** -> death_zones_helpers.Vector2.set (Runtime class dictionary)
- death_zones_helpers.Vector2 - **DECLARES_METHOD** -> death_zones_helpers.Vector2.flatDistTo (Runtime class dictionary)
- death_zones_helpers.Vector2 - **DECLARES_PROPERTY** -> death_zones_helpers.Vector2.y (Runtime property descriptor)
- death_zones_helpers.Vector2 - **DECLARES_METHOD** -> death_zones_helpers.Vector2.tuple (Runtime class dictionary)
- death_zones_helpers.Vector2 - **DECLARES_PROPERTY** -> death_zones_helpers.Vector2.length (Runtime property descriptor)
- death_zones_helpers.Vector2 - **DECLARES_METHOD** -> death_zones_helpers.Vector2.normalise (Runtime class dictionary)
- death_zones_helpers.Vector2 - **DECLARES_PROPERTY** -> death_zones_helpers.Vector2.lengthSquared (Runtime property descriptor)
- death_zones_helpers.Vector2 - **DECLARES_METHOD** -> death_zones_helpers.Vector2.distSqrTo (Runtime class dictionary)
- death_zones_helpers.Vector2 - **DECLARES_METHOD** -> death_zones_helpers.Vector2.distTo (Runtime class dictionary)
- death_zones_helpers.Vector2 - **DECLARES_PROPERTY** -> death_zones_helpers.Vector2.x (Runtime property descriptor)
- death_zones_helpers.Vector2 - **DECLARES_METHOD** -> death_zones_helpers.Vector2.angle (Runtime class dictionary)
- death_zones_helpers.Vector2 - **DECLARES_PROPERTY** -> death_zones_helpers.Vector2.isReference (Runtime property descriptor)
- death_zones_helpers.Vector2 - **DECLARES_METHOD** -> death_zones_helpers.Vector2.cross2D (Runtime class dictionary)
- death_zones_helpers.Vector2 - **DECLARES_METHOD** -> death_zones_helpers.Vector2.getVector (Runtime class dictionary)
- death_zones_helpers.Vector2 - **DECLARES_METHOD** -> death_zones_helpers.Vector2.scale (Runtime class dictionary)
- death_zones_helpers.Vector2 - **DECLARES_METHOD** -> death_zones_helpers.Vector2.setVector (Runtime class dictionary)
- death_zones_helpers.Vector2 - **DECLARES_METHOD** -> death_zones_helpers.Vector2.list (Runtime class dictionary)
- death_zones_helpers.Vector2 - **DECLARES_METHOD** -> death_zones_helpers.Vector2.setPitchYaw (Runtime class dictionary)
- death_zones_helpers.Vector2 - **DECLARES_METHOD** -> death_zones_helpers.Vector2.signedAngle (Runtime class dictionary)
- death_zones_helpers.Vector2 - **DECLARES_METHOD** -> death_zones_helpers.Vector2.flatDistSqrTo (Runtime class dictionary)
- death_zones_helpers.Vector2 - **DECLARES_METHOD** -> death_zones_helpers.Vector2.dot (Runtime class dictionary)