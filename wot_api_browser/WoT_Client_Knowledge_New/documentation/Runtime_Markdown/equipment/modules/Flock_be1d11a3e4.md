# Flock

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Flock
- **Objects:** 62
- **Updated:** 2026-12-02 10:56:51

## Objects

### Flock

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/Flock.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AnimationSequence", 
    "BigWorld", 
    "DebugGizmo", 
    "DebugLine", 
    "DebugPolyLine", 
    "ENVIRONMENT_EFFECTS_CONFIG_FILE", 
    "Flock", 
    "FlockLike", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "Math", 
    "ResMgr", 
    "SoundGroups", 
    "Vector3", 
    "_addModelToScene", 
    "_delModelFromScene", 
    "absolute_import", 
    "division", 
    "math", 
    "math_utils", 
    "random", 
    "xrange"
  ]
}

### Flock.DebugGizmo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "attachTo", 
    "attachToMatrix", 
    "attachToPosition", 
    "setMatrix", 
    "visible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics

### Flock.DebugGizmo.attachTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.DebugGizmo"
}

**Additional Topics:** Logging and Diagnostics

### Flock.DebugGizmo.attachToMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.DebugGizmo"
}

**Additional Topics:** Logging and Diagnostics

### Flock.DebugGizmo.attachToPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.DebugGizmo"
}

**Additional Topics:** Logging and Diagnostics

### Flock.DebugGizmo.setMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.DebugGizmo"
}

**Additional Topics:** Logging and Diagnostics

### Flock.DebugGizmo.visible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.DebugGizmo"
}

**Additional Topics:** Logging and Diagnostics

### Flock.DebugLine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_setThickness", 
    "set", 
    "thickness"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics

### Flock.DebugLine._setThickness

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.DebugLine"
}

**Additional Topics:** Logging and Diagnostics

### Flock.DebugLine.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, start, end)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.DebugLine"
}

**Additional Topics:** Logging and Diagnostics

### Flock.DebugLine.thickness

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Flock.DebugLine"
}

**Additional Topics:** Logging and Diagnostics

### Flock.DebugPolyLine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "set"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics

### Flock.DebugPolyLine.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.DebugPolyLine"
}

**Additional Topics:** Logging and Diagnostics

### Flock.ENVIRONMENT_EFFECTS_CONFIG_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/environment_effects.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Visual Effects, Maps and Environment, Resources and Configuration

### Flock.Flock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CIRCLE_FLIGHT_ABOVE", 
    "CIRCLE_FLIGHT_PROBABILITY", 
    "HEIGHT_CHANGE_DECISION_COUNT", 
    "HEIGHT_CHANGE_SPEED_MULTIPLIER", 
    "HEIGHT_DISPERSION_CORRIDOR", 
    "STRATEGY_FLY_AROUND_CCW", 
    "STRATEGY_FLY_AROUND_CW", 
    "STRATEGY_USUAL_FLY", 
    "_Flock__SoundNames", 
    "_Flock__doAroundCenterFly", 
    "_Flock__doUsualFly", 
    "_Flock__makeDecision", 
    "_Flock__setupFlyAroundCenter", 
    "boidsLanded", 
    "name", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "prerequisites", 
    "set_state"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "Flock.FlockLike"
  ]
}

### Flock.Flock._Flock__doAroundCenterFly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Flock"
}

### Flock.Flock._Flock__doUsualFly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Flock"
}

### Flock.Flock._Flock__makeDecision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Flock"
}

### Flock.Flock._Flock__setupFlyAroundCenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Flock"
}

### Flock.Flock.boidsLanded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Flock"
}

### Flock.Flock.name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Flock"
}

### Flock.Flock.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Flock"
}

### Flock.Flock.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Flock"
}

### Flock.Flock.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Flock"
}

### Flock.Flock.set_state

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Flock"
}

### Flock.FlockLike

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "MAX_DIST_SQ", 
    "_FlockLike__SoundNames", 
    "_addSound", 
    "_delSound", 
    "_getModelsToLoad", 
    "_loadModels", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Flock.FlockLike._addSound

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.FlockLike"
}

**Additional Topics:** Sound and Audio

### Flock.FlockLike._delSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.FlockLike"
}

**Additional Topics:** Sound and Audio

### Flock.FlockLike._getModelsToLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.FlockLike"
}

**Additional Topics:** Battle Modes and Scenarios

### Flock.FlockLike._loadModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.FlockLike"
}

**Additional Topics:** Battle Modes and Scenarios

### Flock.FlockLike.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.FlockLike"
}

**Additional Topics:** Damage and Destruction

### Flock.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### Flock.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Flock.Vector3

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

### Flock.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Vector3"
}

**Additional Topics:** Store and Purchases

### Flock.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Vector3"
}

**Additional Topics:** Controls and Input

### Flock.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Vector3"
}

**Additional Topics:** Controls and Input

### Flock.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Vector3"
}

**Additional Topics:** Store and Purchases

### Flock.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Flock.Vector3"
}

### Flock.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Flock.Vector3"
}

### Flock._addModelToScene

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios

### Flock._delModelFromScene

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios

### Flock.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- Flock - **IMPORTS** -> random (Runtime module namespace reference)
- Flock.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Flock.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- Flock.Vector3 - **DECLARES_METHOD** -> Flock.Vector3.set (Runtime class dictionary)
- Flock.Vector3 - **DECLARES_METHOD** -> Flock.Vector3.flatDistTo (Runtime class dictionary)
- Flock.Vector3 - **DECLARES_METHOD** -> Flock.Vector3.distTo (Runtime class dictionary)
- Flock.Vector3 - **DECLARES_PROPERTY** -> Flock.Vector3.pitch (Runtime property descriptor)
- Flock.Vector3 - **DECLARES_METHOD** -> Flock.Vector3.distSqrTo (Runtime class dictionary)
- Flock.Vector3 - **DECLARES_METHOD** -> Flock.Vector3.cross2D (Runtime class dictionary)
- Flock.Vector3 - **DECLARES_METHOD** -> Flock.Vector3.scale (Runtime class dictionary)
- Flock.Vector3 - **DECLARES_METHOD** -> Flock.Vector3.angle (Runtime class dictionary)
- Flock.Vector3 - **DECLARES_METHOD** -> Flock.Vector3.setVector (Runtime class dictionary)
- Flock.Vector3 - **DECLARES_PROPERTY** -> Flock.Vector3.yaw (Runtime property descriptor)
- Flock.Vector3 - **DECLARES_METHOD** -> Flock.Vector3.getVector (Runtime class dictionary)
- Flock.Vector3 - **DECLARES_METHOD** -> Flock.Vector3.isZero (Runtime class dictionary)
- Flock.Vector3 - **DECLARES_PROPERTY** -> Flock.Vector3.lengthSquared (Runtime property descriptor)
- Flock.Vector3 - **DECLARES_METHOD** -> Flock.Vector3.tuple (Runtime class dictionary)
- Flock.Vector3 - **DECLARES_METHOD** -> Flock.Vector3.normalise (Runtime class dictionary)
- Flock.Vector3 - **DECLARES_METHOD** -> Flock.Vector3.setPitchYaw (Runtime class dictionary)
- Flock.Vector3 - **DECLARES_PROPERTY** -> Flock.Vector3.isReference (Runtime property descriptor)
- Flock.Vector3 - **DECLARES_PROPERTY** -> Flock.Vector3.z (Runtime property descriptor)
- Flock.Vector3 - **DECLARES_METHOD** -> Flock.Vector3.list (Runtime class dictionary)
- Flock.Vector3 - **DECLARES_METHOD** -> Flock.Vector3.signedAngle (Runtime class dictionary)
- Flock.Vector3 - **DECLARES_METHOD** -> Flock.Vector3.flatDistSqrTo (Runtime class dictionary)
- Flock.Vector3 - **DECLARES_PROPERTY** -> Flock.Vector3.length (Runtime property descriptor)
- Flock.Vector3 - **DECLARES_PROPERTY** -> Flock.Vector3.y (Runtime property descriptor)
- Flock.Vector3 - **DECLARES_PROPERTY** -> Flock.Vector3.x (Runtime property descriptor)
- Flock.Vector3 - **DECLARES_METHOD** -> Flock.Vector3.dot (Runtime class dictionary)
- Flock - **IMPORTS** -> AnimationSequence (Runtime module namespace reference)
- Flock - **IMPORTS** -> math_utils (Runtime module namespace reference)
- Flock - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- Flock - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- Flock.DebugGizmo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Flock.DebugGizmo - **DECLARES_METHOD** -> Flock.DebugGizmo.attachToMatrix (Runtime class dictionary)
- Flock.DebugGizmo - **DECLARES_METHOD** -> Flock.DebugGizmo.setMatrix (Runtime class dictionary)
- Flock.DebugGizmo - **DECLARES_METHOD** -> Flock.DebugGizmo.attachToPosition (Runtime class dictionary)
- Flock.DebugGizmo - **DECLARES_METHOD** -> Flock.DebugGizmo.visible (Runtime class dictionary)
- Flock.DebugGizmo - **DECLARES_METHOD** -> Flock.DebugGizmo.attachTo (Runtime class dictionary)
- Flock.FlockLike - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Flock.FlockLike - **DECLARES_METHOD** -> Flock.FlockLike._addSound (Runtime class dictionary)
- Flock.FlockLike - **DECLARES_METHOD** -> Flock.FlockLike._getModelsToLoad (Runtime class dictionary)
- Flock.FlockLike - **DECLARES_METHOD** -> Flock.FlockLike._loadModels (Runtime class dictionary)
- Flock.FlockLike - **DECLARES_METHOD** -> Flock.FlockLike.destroy (Runtime class dictionary)
- Flock.FlockLike - **DECLARES_METHOD** -> Flock.FlockLike._delSound (Runtime class dictionary)
- Flock.DebugPolyLine - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Flock.DebugPolyLine - **DECLARES_METHOD** -> Flock.DebugPolyLine.set (Runtime class dictionary)
- Flock - **IMPORTS** -> Math (Runtime module namespace reference)
- Flock - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- Flock.DebugLine - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Flock.DebugLine - **DECLARES_METHOD** -> Flock.DebugLine.set (Runtime class dictionary)
- Flock.DebugLine - **DECLARES_METHOD** -> Flock.DebugLine._setThickness (Runtime class dictionary)
- Flock.DebugLine - **DECLARES_PROPERTY** -> Flock.DebugLine.thickness (Runtime property descriptor)
- Flock.Flock - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- Flock.Flock - **INHERITS** -> Flock.FlockLike (Runtime class __bases__)
- Flock.Flock - **DECLARES_METHOD** -> Flock.Flock.set_state (Runtime class dictionary)
- Flock.Flock - **DECLARES_METHOD** -> Flock.Flock._Flock__doAroundCenterFly (Runtime class dictionary)
- Flock.Flock - **DECLARES_METHOD** -> Flock.Flock.boidsLanded (Runtime class dictionary)
- Flock.Flock - **DECLARES_METHOD** -> Flock.Flock._Flock__doUsualFly (Runtime class dictionary)
- Flock.Flock - **DECLARES_METHOD** -> Flock.Flock._Flock__makeDecision (Runtime class dictionary)
- Flock.Flock - **DECLARES_METHOD** -> Flock.Flock.onLeaveWorld (Runtime class dictionary)
- Flock.Flock - **DECLARES_METHOD** -> Flock.Flock.name (Runtime class dictionary)
- Flock.Flock - **DECLARES_METHOD** -> Flock.Flock._Flock__setupFlyAroundCenter (Runtime class dictionary)
- Flock.Flock - **DECLARES_METHOD** -> Flock.Flock.prerequisites (Runtime class dictionary)
- Flock.Flock - **DECLARES_METHOD** -> Flock.Flock.onEnterWorld (Runtime class dictionary)
- Flock - **IMPORTS** -> math (Runtime module namespace reference)