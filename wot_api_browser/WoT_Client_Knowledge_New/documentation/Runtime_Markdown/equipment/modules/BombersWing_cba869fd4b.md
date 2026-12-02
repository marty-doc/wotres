# BombersWing

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/BombersWing
- **Objects:** 96
- **Updated:** 2026-12-02 10:56:44

## Objects

### BombersWing

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/BombersWing.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "AREA_LENGTH_SCALE_FACTOR", 
    "AnimationSequence", 
    "BigWorld", 
    "Bomber", 
    "BomberDesc", 
    "BombersWing", 
    "CallbackDelayer", 
    "CompoundBomber", 
    "CurveControlPoint", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "SoundGroups", 
    "Vector3", 
    "_GRAVITY", 
    "_INITIAL_RETREAT_SHIFT", 
    "_MINIMAL_RETREAT_HEIGHT", 
    "_MINIMAL_RETREAT_VELOCITY_FACTOR", 
    "_RETREAT_SUBDIVISION_FACTOR", 
    "absolute_import", 
    "division", 
    "helpers", 
    "lmap", 
    "lzip", 
    "makeCallbackWeak", 
    "math", 
    "namedtuple", 
    "vehicles"
  ]
}

### BombersWing.AREA_LENGTH_SCALE_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.05

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### BombersWing.Bomber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ROLL_SPEED", 
    "_Bomber__onFlightStarted", 
    "_loadRes", 
    "_onAttackEnded", 
    "_onModelLoaded", 
    "_playSound", 
    "addControlPoint", 
    "destroy", 
    "model", 
    "motor", 
    "setVisible", 
    "startAttack", 
    "timeOffset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BombersWing.Bomber._Bomber__onFlightStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Bomber"
}

### BombersWing.Bomber._loadRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Bomber"
}

### BombersWing.Bomber._onAttackEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, velocity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Bomber"
}

### BombersWing.Bomber._onModelLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Bomber"
}

**Additional Topics:** Battle Modes and Scenarios

### BombersWing.Bomber._playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Bomber"
}

**Additional Topics:** Sound and Audio

### BombersWing.Bomber.addControlPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Bomber"
}

### BombersWing.Bomber.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Bomber"
}

**Additional Topics:** Damage and Destruction

### BombersWing.Bomber.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.Bomber"
}

**Additional Topics:** Battle Modes and Scenarios

### BombersWing.Bomber.motor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.Bomber"
}

### BombersWing.Bomber.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Bomber"
}

### BombersWing.Bomber.startAttack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAttacking)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Bomber"
}

### BombersWing.Bomber.timeOffset

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.Bomber"
}

### BombersWing.BomberDesc

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BomberDesc(modelName, soundEvent, initPointA, initPointB, flyAnimation)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "flyAnimation", 
    "initPointA", 
    "initPointB", 
    "modelName", 
    "soundEvent"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Sound and Audio, Animation, Battle Modes and Scenarios, Events and Handlers

### BombersWing.BomberDesc._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.BomberDesc"
}

### BombersWing.BomberDesc._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BomberDesc object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.BomberDesc"
}

### BombersWing.BomberDesc._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BomberDesc object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.BomberDesc"
}

### BombersWing.BomberDesc.flyAnimation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.BomberDesc"
}

**Additional Topics:** Animation

### BombersWing.BomberDesc.initPointA

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.BomberDesc"
}

### BombersWing.BomberDesc.initPointB

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.BomberDesc"
}

### BombersWing.BomberDesc.modelName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.BomberDesc"
}

**Additional Topics:** Battle Modes and Scenarios

### BombersWing.BomberDesc.soundEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.BomberDesc"
}

**Additional Topics:** Sound and Audio, Events and Handlers

### BombersWing.BombersWing

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_BombersWing__calculateDirAndNorm", 
    "_BombersWing__calculateOffset", 
    "_BombersWing__calculateSpeed", 
    "_BombersWing__convertTime", 
    "_BombersWing__generateRetreatPoints", 
    "_BombersWing__generateRetreatTrajectory", 
    "_BombersWing__onFlightComplete", 
    "_BombersWing__readData", 
    "addControlPoint", 
    "destroy", 
    "setVisible", 
    "withdrawn"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### BombersWing.BombersWing._BombersWing__calculateDirAndNorm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.BombersWing"
}

### BombersWing.BombersWing._BombersWing__calculateOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offset, flatDirAndNorm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.BombersWing"
}

### BombersWing.BombersWing._BombersWing__calculateSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, start, finish)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.BombersWing"
}

**Additional Topics:** Vehicle Physics and Movement

### BombersWing.BombersWing._BombersWing__convertTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.BombersWing"
}

### BombersWing.BombersWing._BombersWing__generateRetreatPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bombingEndPosition, bombingEndTime, positions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.BombersWing"
}

### BombersWing.BombersWing._BombersWing__generateRetreatTrajectory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idealFlightHeight, bombingEndPosition, bombingDir, bombingEndTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.BombersWing"
}

**Additional Topics:** Ballistics and Shells

### BombersWing.BombersWing._BombersWing__onFlightComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.BombersWing"
}

### BombersWing.BombersWing._BombersWing__readData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.BombersWing"
}

### BombersWing.BombersWing.addControlPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curveControlPoints, bombing)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.BombersWing"
}

### BombersWing.BombersWing.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.BombersWing"
}

**Additional Topics:** Damage and Destruction

### BombersWing.BombersWing.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.BombersWing"
}

### BombersWing.BombersWing.withdrawn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.BombersWing"
}

### BombersWing.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### BombersWing.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### BombersWing.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### BombersWing.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### BombersWing.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Events and Handlers, Timers and Scheduling

### BombersWing.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### BombersWing.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### BombersWing.CompoundBomber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_CompoundBomber__onFlightStarted", 
    "_loadRes", 
    "_onAttackEnded", 
    "_onModelLoaded", 
    "destroy", 
    "setTrigger", 
    "tick"
  ], 
  "bases": [
    "BombersWing.Bomber"
  ]
}

### BombersWing.CompoundBomber._CompoundBomber__onFlightStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.CompoundBomber"
}

### BombersWing.CompoundBomber._loadRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.CompoundBomber"
}

### BombersWing.CompoundBomber._onAttackEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, velocity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.CompoundBomber"
}

### BombersWing.CompoundBomber._onModelLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.CompoundBomber"
}

**Additional Topics:** Battle Modes and Scenarios

### BombersWing.CompoundBomber.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.CompoundBomber"
}

**Additional Topics:** Damage and Destruction

### BombersWing.CompoundBomber.setTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, triggerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.CompoundBomber"
}

### BombersWing.CompoundBomber.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentTime, timeDelta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.CompoundBomber"
}

**Additional Topics:** Timers and Scheduling

### BombersWing.CurveControlPoint

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CurveControlPoint(position, direction, time)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "direction", 
    "position", 
    "time"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### BombersWing.CurveControlPoint._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.CurveControlPoint"
}

### BombersWing.CurveControlPoint._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CurveControlPoint object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.CurveControlPoint"
}

### BombersWing.CurveControlPoint._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CurveControlPoint object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.CurveControlPoint"
}

### BombersWing.CurveControlPoint.direction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.CurveControlPoint"
}

### BombersWing.CurveControlPoint.position

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.CurveControlPoint"
}

### BombersWing.CurveControlPoint.time

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.CurveControlPoint"
}

### BombersWing.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### BombersWing.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### BombersWing.Vector3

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

### BombersWing.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Vector3"
}

**Additional Topics:** Store and Purchases

### BombersWing.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Vector3"
}

**Additional Topics:** Controls and Input

### BombersWing.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Vector3"
}

**Additional Topics:** Controls and Input

### BombersWing.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Vector3"
}

**Additional Topics:** Store and Purchases

### BombersWing.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BombersWing.Vector3"
}

### BombersWing.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "BombersWing.Vector3"
}

### BombersWing._GRAVITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

9.81

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Ballistics and Shells

### BombersWing._INITIAL_RETREAT_SHIFT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

200.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### BombersWing._MINIMAL_RETREAT_HEIGHT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

25

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### BombersWing._MINIMAL_RETREAT_VELOCITY_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### BombersWing._RETREAT_SUBDIVISION_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### BombersWing.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Maps and Environment

### BombersWing.lzip

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### BombersWing.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### BombersWing.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- BombersWing - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- BombersWing.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- BombersWing.CallbackDelayer - **DECLARES_METHOD** -> BombersWing.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- BombersWing.CallbackDelayer - **DECLARES_METHOD** -> BombersWing.CallbackDelayer.delayCallback (Runtime class dictionary)
- BombersWing.CallbackDelayer - **DECLARES_METHOD** -> BombersWing.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- BombersWing.CallbackDelayer - **DECLARES_METHOD** -> BombersWing.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- BombersWing.CallbackDelayer - **DECLARES_METHOD** -> BombersWing.CallbackDelayer.destroy (Runtime class dictionary)
- BombersWing.CallbackDelayer - **DECLARES_METHOD** -> BombersWing.CallbackDelayer.stopCallback (Runtime class dictionary)
- BombersWing.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- BombersWing.Vector3 - **DECLARES_METHOD** -> BombersWing.Vector3.set (Runtime class dictionary)
- BombersWing.Vector3 - **DECLARES_METHOD** -> BombersWing.Vector3.flatDistTo (Runtime class dictionary)
- BombersWing.Vector3 - **DECLARES_METHOD** -> BombersWing.Vector3.distTo (Runtime class dictionary)
- BombersWing.Vector3 - **DECLARES_PROPERTY** -> BombersWing.Vector3.pitch (Runtime property descriptor)
- BombersWing.Vector3 - **DECLARES_METHOD** -> BombersWing.Vector3.distSqrTo (Runtime class dictionary)
- BombersWing.Vector3 - **DECLARES_METHOD** -> BombersWing.Vector3.cross2D (Runtime class dictionary)
- BombersWing.Vector3 - **DECLARES_METHOD** -> BombersWing.Vector3.scale (Runtime class dictionary)
- BombersWing.Vector3 - **DECLARES_METHOD** -> BombersWing.Vector3.angle (Runtime class dictionary)
- BombersWing.Vector3 - **DECLARES_METHOD** -> BombersWing.Vector3.setVector (Runtime class dictionary)
- BombersWing.Vector3 - **DECLARES_PROPERTY** -> BombersWing.Vector3.yaw (Runtime property descriptor)
- BombersWing.Vector3 - **DECLARES_METHOD** -> BombersWing.Vector3.getVector (Runtime class dictionary)
- BombersWing.Vector3 - **DECLARES_METHOD** -> BombersWing.Vector3.isZero (Runtime class dictionary)
- BombersWing.Vector3 - **DECLARES_PROPERTY** -> BombersWing.Vector3.lengthSquared (Runtime property descriptor)
- BombersWing.Vector3 - **DECLARES_METHOD** -> BombersWing.Vector3.tuple (Runtime class dictionary)
- BombersWing.Vector3 - **DECLARES_METHOD** -> BombersWing.Vector3.normalise (Runtime class dictionary)
- BombersWing.Vector3 - **DECLARES_METHOD** -> BombersWing.Vector3.setPitchYaw (Runtime class dictionary)
- BombersWing.Vector3 - **DECLARES_PROPERTY** -> BombersWing.Vector3.isReference (Runtime property descriptor)
- BombersWing.Vector3 - **DECLARES_PROPERTY** -> BombersWing.Vector3.z (Runtime property descriptor)
- BombersWing.Vector3 - **DECLARES_METHOD** -> BombersWing.Vector3.list (Runtime class dictionary)
- BombersWing.Vector3 - **DECLARES_METHOD** -> BombersWing.Vector3.signedAngle (Runtime class dictionary)
- BombersWing.Vector3 - **DECLARES_METHOD** -> BombersWing.Vector3.flatDistSqrTo (Runtime class dictionary)
- BombersWing.Vector3 - **DECLARES_PROPERTY** -> BombersWing.Vector3.length (Runtime property descriptor)
- BombersWing.Vector3 - **DECLARES_PROPERTY** -> BombersWing.Vector3.y (Runtime property descriptor)
- BombersWing.Vector3 - **DECLARES_PROPERTY** -> BombersWing.Vector3.x (Runtime property descriptor)
- BombersWing.Vector3 - **DECLARES_METHOD** -> BombersWing.Vector3.dot (Runtime class dictionary)
- BombersWing - **IMPORTS** -> AnimationSequence (Runtime module namespace reference)
- BombersWing.BombersWing - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- BombersWing.BombersWing - **DECLARES_METHOD** -> BombersWing.BombersWing._BombersWing__convertTime (Runtime class dictionary)
- BombersWing.BombersWing - **DECLARES_METHOD** -> BombersWing.BombersWing._BombersWing__calculateSpeed (Runtime class dictionary)
- BombersWing.BombersWing - **DECLARES_METHOD** -> BombersWing.BombersWing._BombersWing__generateRetreatPoints (Runtime class dictionary)
- BombersWing.BombersWing - **DECLARES_METHOD** -> BombersWing.BombersWing._BombersWing__calculateOffset (Runtime class dictionary)
- BombersWing.BombersWing - **DECLARES_METHOD** -> BombersWing.BombersWing._BombersWing__calculateDirAndNorm (Runtime class dictionary)
- BombersWing.BombersWing - **DECLARES_METHOD** -> BombersWing.BombersWing.addControlPoint (Runtime class dictionary)
- BombersWing.BombersWing - **DECLARES_METHOD** -> BombersWing.BombersWing._BombersWing__generateRetreatTrajectory (Runtime class dictionary)
- BombersWing.BombersWing - **DECLARES_METHOD** -> BombersWing.BombersWing.destroy (Runtime class dictionary)
- BombersWing.BombersWing - **DECLARES_METHOD** -> BombersWing.BombersWing._BombersWing__readData (Runtime class dictionary)
- BombersWing.BombersWing - **DECLARES_METHOD** -> BombersWing.BombersWing._BombersWing__onFlightComplete (Runtime class dictionary)
- BombersWing.BombersWing - **DECLARES_METHOD** -> BombersWing.BombersWing.setVisible (Runtime class dictionary)
- BombersWing.BombersWing - **DECLARES_PROPERTY** -> BombersWing.BombersWing.withdrawn (Runtime property descriptor)
- BombersWing - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- BombersWing.CompoundBomber - **INHERITS** -> BombersWing.Bomber (Runtime class __bases__)
- BombersWing.CompoundBomber - **DECLARES_METHOD** -> BombersWing.CompoundBomber._CompoundBomber__onFlightStarted (Runtime class dictionary)
- BombersWing.CompoundBomber - **DECLARES_METHOD** -> BombersWing.CompoundBomber._onModelLoaded (Runtime class dictionary)
- BombersWing.CompoundBomber - **DECLARES_METHOD** -> BombersWing.CompoundBomber._onAttackEnded (Runtime class dictionary)
- BombersWing.CompoundBomber - **DECLARES_METHOD** -> BombersWing.CompoundBomber.destroy (Runtime class dictionary)
- BombersWing.CompoundBomber - **DECLARES_METHOD** -> BombersWing.CompoundBomber.tick (Runtime class dictionary)
- BombersWing.CompoundBomber - **DECLARES_METHOD** -> BombersWing.CompoundBomber.setTrigger (Runtime class dictionary)
- BombersWing.CompoundBomber - **DECLARES_METHOD** -> BombersWing.CompoundBomber._loadRes (Runtime class dictionary)
- BombersWing.CurveControlPoint - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- BombersWing.CurveControlPoint - **DECLARES_METHOD** -> BombersWing.CurveControlPoint._make (Runtime class dictionary)
- BombersWing.CurveControlPoint - **DECLARES_PROPERTY** -> BombersWing.CurveControlPoint.direction (Runtime property descriptor)
- BombersWing.CurveControlPoint - **DECLARES_METHOD** -> BombersWing.CurveControlPoint._replace (Runtime class dictionary)
- BombersWing.CurveControlPoint - **DECLARES_METHOD** -> BombersWing.CurveControlPoint._asdict (Runtime class dictionary)
- BombersWing.CurveControlPoint - **DECLARES_PROPERTY** -> BombersWing.CurveControlPoint.time (Runtime property descriptor)
- BombersWing.CurveControlPoint - **DECLARES_PROPERTY** -> BombersWing.CurveControlPoint.position (Runtime property descriptor)
- BombersWing - **IMPORTS** -> math (Runtime module namespace reference)
- BombersWing - **IMPORTS** -> helpers (Runtime module namespace reference)
- BombersWing.Bomber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BombersWing.Bomber - **DECLARES_METHOD** -> BombersWing.Bomber.startAttack (Runtime class dictionary)
- BombersWing.Bomber - **DECLARES_METHOD** -> BombersWing.Bomber._playSound (Runtime class dictionary)
- BombersWing.Bomber - **DECLARES_METHOD** -> BombersWing.Bomber._onAttackEnded (Runtime class dictionary)
- BombersWing.Bomber - **DECLARES_METHOD** -> BombersWing.Bomber._Bomber__onFlightStarted (Runtime class dictionary)
- BombersWing.Bomber - **DECLARES_METHOD** -> BombersWing.Bomber.addControlPoint (Runtime class dictionary)
- BombersWing.Bomber - **DECLARES_PROPERTY** -> BombersWing.Bomber.motor (Runtime property descriptor)
- BombersWing.Bomber - **DECLARES_PROPERTY** -> BombersWing.Bomber.timeOffset (Runtime property descriptor)
- BombersWing.Bomber - **DECLARES_METHOD** -> BombersWing.Bomber.destroy (Runtime class dictionary)
- BombersWing.Bomber - **DECLARES_PROPERTY** -> BombersWing.Bomber.model (Runtime property descriptor)
- BombersWing.Bomber - **DECLARES_METHOD** -> BombersWing.Bomber.setVisible (Runtime class dictionary)
- BombersWing.Bomber - **DECLARES_METHOD** -> BombersWing.Bomber._onModelLoaded (Runtime class dictionary)
- BombersWing.Bomber - **DECLARES_METHOD** -> BombersWing.Bomber._loadRes (Runtime class dictionary)
- BombersWing.BomberDesc - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- BombersWing.BomberDesc - **DECLARES_METHOD** -> BombersWing.BomberDesc._make (Runtime class dictionary)
- BombersWing.BomberDesc - **DECLARES_METHOD** -> BombersWing.BomberDesc._replace (Runtime class dictionary)
- BombersWing.BomberDesc - **DECLARES_METHOD** -> BombersWing.BomberDesc._asdict (Runtime class dictionary)
- BombersWing.BomberDesc - **DECLARES_PROPERTY** -> BombersWing.BomberDesc.modelName (Runtime property descriptor)
- BombersWing.BomberDesc - **DECLARES_PROPERTY** -> BombersWing.BomberDesc.initPointB (Runtime property descriptor)
- BombersWing.BomberDesc - **DECLARES_PROPERTY** -> BombersWing.BomberDesc.initPointA (Runtime property descriptor)
- BombersWing.BomberDesc - **DECLARES_PROPERTY** -> BombersWing.BomberDesc.flyAnimation (Runtime property descriptor)
- BombersWing.BomberDesc - **DECLARES_PROPERTY** -> BombersWing.BomberDesc.soundEvent (Runtime property descriptor)
- BombersWing - **IMPORTS** -> BigWorld (Runtime module namespace reference)