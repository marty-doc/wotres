# AvatarInputHandler.AimingSystems

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Aiming and Accuracy
- **Identifier:** REPL://module/AvatarInputHandler.AimingSystems
- **Objects:** 73
- **Updated:** 2026-12-02 10:56:37

## Objects

### AvatarInputHandler.AimingSystems

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/AimingSystems/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "BigWorld", 
    "CollisionStrategy", 
    "EntityCollisionData", 
    "IAimingSystem", 
    "Math", 
    "MatrixProviders", 
    "SHOT_POINT_PLANAR_DEFAULT_MIN_DISTANCE", 
    "SPG_MINIMAL_AIMING_RADIUS", 
    "SPG_MINIMAL_AIMING_RADIUS_SQ", 
    "ShadowEffect", 
    "TankPartNames", 
    "Vector3", 
    "_getDesiredShotPointUncached", 
    "_logger", 
    "_trackcalls", 
    "absolute_import", 
    "collideDynamicAndStatic", 
    "collideVehiclesAndStaticScene", 
    "disableShotPointCache", 
    "g_desiredShotPoint", 
    "g_frameStamp", 
    "getCappedShotTargetInfos", 
    "getCenteredPlayerGunMat", 
    "getDesiredShotPoint", 
    "getGunJointMat", 
    "getGunMatrixProvider", 
    "getPlayerGunMat", 
    "getPlayerTurretMats", 
    "getShotTargetInfo", 
    "getTurretJointMat", 
    "getTurretJointOffset", 
    "getTurretMatrixProvider", 
    "getTurretYawGunPitch", 
    "logging", 
    "magnetic_aim", 
    "math", 
    "math_utils", 
    "shootInSkyPoint", 
    "shootInSkyPointHelper", 
    "wraps"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.CollisionStrategy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "COLLIDE_DYNAMIC_AND_STATIC", 
    "COLLIDE_VEHICLES_AND_STATIC_SCENE", 
    "getCollisionFunction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.CollisionStrategy.getCollisionFunction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collisionStrategy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.CollisionStrategy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.EntityCollisionData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EntityCollisionData__isVehicle", 
    "armor", 
    "entity", 
    "hitAngleCos", 
    "isVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.AimingSystems.EntityCollisionData.isVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.EntityCollisionData"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.AimingSystems.IAimingSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "aimMatrix", 
    "destroy", 
    "disable", 
    "enable", 
    "getDesiredShotPoint", 
    "getShotPoint", 
    "getZoom", 
    "handleMovement", 
    "matrix", 
    "setAimingLimits", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.IAimingSystem.aimMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.IAimingSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.IAimingSystem.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.IAimingSystem"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.AimingSystems.IAimingSystem.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.IAimingSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.IAimingSystem.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.IAimingSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.IAimingSystem.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.IAimingSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.IAimingSystem.getShotPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.IAimingSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.IAimingSystem.getZoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.IAimingSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.IAimingSystem.handleMovement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.IAimingSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.IAimingSystem.matrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.IAimingSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.IAimingSystem.setAimingLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distances)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.IAimingSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.IAimingSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.IAimingSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.MatrixProviders

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "product"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.MatrixProviders.product

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.MatrixProviders"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.SHOT_POINT_PLANAR_DEFAULT_MIN_DISTANCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.SPG_MINIMAL_AIMING_RADIUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.SPG_MINIMAL_AIMING_RADIUS_SQ

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

225.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.TankPartNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.TankPartNames.getActualNodeNameByPartName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.TankPartNames"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.TankPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.TankPartNames"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems._getDesiredShotPointUncached

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (start, direction, onlyOnGround, isStrategicMode, terrainOnlyCheck, shotDistance)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems._trackcalls

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.AimingSystems.collideDynamicAndStatic

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.collideVehiclesAndStaticScene

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.disableShotPointCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (f)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.g_frameStamp

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.getCappedShotTargetInfos

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shotPos, shotVec, gravity, shotDescr, vehicleID, minBounds, maxBounds, collisionStrategy)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.getCenteredPlayerGunMat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (turretYaw=0.0, gunPitch=0.0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.getDesiredShotPoint

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.getGunJointMat

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.getGunMatrixProvider

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleTypeDescriptor, turretMatrixProvider, gunPitchMatrixProvider)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.getPlayerGunMat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (turretYaw=0.0, gunPitch=0.0, overrideTurretLocalZ=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.getPlayerTurretMats

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (turretYaw=0.0, gunPitch=0.0, overrideTurretLocalZ=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.getShotTargetInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, preferredTargetPoint, gunRotator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.getTurretJointMat

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.getTurretJointOffset

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleTypeDescriptor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.getTurretMatrixProvider

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleTypeDescriptor, vehicleMatrixProvider, turretYawMatrixProvider)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.getTurretYawGunPitch

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.shootInSkyPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.shootInSkyPointHelper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

## Relationships

- AvatarInputHandler.AimingSystems.IAimingSystem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.AimingSystems.IAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.IAimingSystem.enable (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.IAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.IAimingSystem.matrix (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.IAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.IAimingSystem.getShotPoint (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.IAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.IAimingSystem.update (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.IAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.IAimingSystem.setAimingLimits (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.IAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.IAimingSystem.getZoom (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.IAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.IAimingSystem.disable (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.IAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.IAimingSystem.destroy (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.IAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.IAimingSystem.aimMatrix (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.IAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.IAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.IAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.IAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.MatrixProviders - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.AimingSystems.MatrixProviders - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.MatrixProviders.product (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.Vector3.set (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.Vector3.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.Vector3.distTo (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.Vector3.pitch (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.Vector3.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.Vector3.cross2D (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.Vector3.scale (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.Vector3.angle (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.Vector3.setVector (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.Vector3.yaw (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.Vector3.getVector (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.Vector3.isZero (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.Vector3.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.Vector3.tuple (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.Vector3.normalise (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.Vector3.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.Vector3.isReference (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.Vector3.z (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.Vector3.list (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.Vector3.signedAngle (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.Vector3.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.Vector3.length (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.Vector3.y (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.Vector3.x (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.Vector3.dot (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.EntityCollisionData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.AimingSystems.EntityCollisionData - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.EntityCollisionData.isVehicle (Runtime class dictionary)
- AvatarInputHandler.AimingSystems - **IMPORTS** -> AvatarInputHandler.AimingSystems.magnetic_aim (Runtime module namespace reference)
- AvatarInputHandler.AimingSystems - **IMPORTS** -> Math (Runtime module namespace reference)
- AvatarInputHandler.AimingSystems - **IMPORTS** -> math (Runtime module namespace reference)
- AvatarInputHandler.AimingSystems - **IMPORTS** -> AvatarInputHandler.AimingSystems.ShadowEffect (Runtime module namespace reference)
- AvatarInputHandler.AimingSystems - **IMPORTS** -> logging (Runtime module namespace reference)
- AvatarInputHandler.AimingSystems - **IMPORTS** -> math_utils (Runtime module namespace reference)
- AvatarInputHandler.AimingSystems - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.AimingSystems - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AvatarInputHandler.AimingSystems.TankPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.AimingSystems.TankPartNames - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.TankPartNames - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.TankPartNames.getIdx (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.CollisionStrategy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.AimingSystems.CollisionStrategy - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.CollisionStrategy.getCollisionFunction (Runtime class dictionary)