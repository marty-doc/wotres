# grinch.avatar_input_handler.grinch_map_case_mode

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/grinch.avatar_input_handler.grinch_map_case_mode
- **Objects:** 114
- **Updated:** 2026-12-02 11:00:08

## Objects

### grinch.avatar_input_handler.grinch_map_case_mode

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/avatar_input_handler/grinch_map_case_mode.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "AimingSystems", 
    "ArcadeCamera", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "CollisionFlags", 
    "CommandMapping", 
    "GrinchArcadeMapCaseControlMode", 
    "GrinchMissileReticle", 
    "GrinchTurretStrikeSelector", 
    "List", 
    "MISSILE_ABILITY_EQUIPMENT_ID", 
    "MapCaseMode", 
    "NULL_ENTITY_ID", 
    "SWITCHING_AREA_PERCENTAGE", 
    "TRACKING_COMPONENT_NAME", 
    "TURRET_MINIMUM_ROTATION", 
    "TURRET_SPHERE_COLLIDER_RADIUS", 
    "TYPE_CHECKING", 
    "Vector2", 
    "Vector3", 
    "Vector4", 
    "Y_CENTER_OFFSET_PERCENTAGE", 
    "_DIR_UP", 
    "_MissilesStrikeSelector", 
    "_SQRT_2", 
    "absolute_import", 
    "cameras", 
    "division", 
    "getPointOnScreen", 
    "getVisibilityCheckPointsGen", 
    "isPointOnScreen", 
    "isVehicleVisible", 
    "isVehicleVisibleFromPlayersTurret", 
    "math"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.CollisionFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "TRIANGLE_BLENDED", 
    "TRIANGLE_CAMERANOCOLLIDE", 
    "TRIANGLE_COLLISIONFLAG_MASK", 
    "TRIANGLE_DOUBLESIDED", 
    "TRIANGLE_MATERIALKIND_MASK", 
    "TRIANGLE_MATERIALKIND_SHIFT", 
    "TRIANGLE_NOCOLLIDE", 
    "TRIANGLE_NOT_IN_BSP", 
    "TRIANGLE_PROJECTILENOCOLLIDE", 
    "TRIANGLE_TERRAIN", 
    "TRIANGLE_TRANSPARENT", 
    "TRIANGLE_WATER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "MODE_NAME", 
    "SNIPER_MODE", 
    "_createCamera", 
    "_getCameraDesiredShotPoint", 
    "_getPreferedPositionOnQuit", 
    "_initCamera", 
    "destroy", 
    "disable", 
    "enable", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
  ]
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode._createCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode._getCameraDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode._getPreferedPositionOnQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode._initCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Entities and Components, Equipment and Consumables

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Aiming and Accuracy, Entities and Components

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getPointDistanceFromOffsetCenter", 
    "_intersected", 
    "_isTargetInFrontOfTurret", 
    "_isTurretInCorrectRotation", 
    "_pickTarget", 
    "_validateVehicle", 
    "processSelection"
  ], 
  "bases": [
    "grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector"
  ]
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._getPointDistanceFromOffsetCenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._intersected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._isTargetInFrontOfTurret

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, turretVisionAngle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._isTurretInCorrectRotation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._pickTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._validateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle.processSelection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchTurretStrikeSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_isTerrain", 
    "_validatePosition"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchTurretStrikeSelector._isTerrain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchTurretStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchTurretStrikeSelector._validatePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchTurretStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.List"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.MISSILE_ABILITY_EQUIPMENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

22011

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.NULL_ENTITY_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.grinch_map_case_mode.SWITCHING_AREA_PERCENTAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.04

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.TRACKING_COMPONENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

target_locking_ability

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.avatar_input_handler.grinch_map_case_mode.TURRET_MINIMUM_ROTATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.75

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.TURRET_SPHERE_COLLIDER_RADIUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector2) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector2, arg0: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3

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

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector4, arg0: Vector4) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector4, arg0: Vector4) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector4) -> Vector4

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector4) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector4) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector4, arg0: float) -> Vector4

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector4, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector4, arg0: Vector4) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector4) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.w

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.Y_CENTER_OFFSET_PERCENTAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.08

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_intersected", 
    "destroy", 
    "processSelection", 
    "tick"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._DefaultStrikeSelector", 
    "AvatarInputHandler.MapCaseMode._VehiclesSelector"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector._intersected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector.processSelection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode._SQRT_2

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.41421356237

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.getPointOnScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (point)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.avatar_input_handler.grinch_map_case_mode.getVisibilityCheckPointsGen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.grinch_map_case_mode.isPointOnScreen

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.avatar_input_handler.grinch_map_case_mode.isVehicleVisible

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.grinch_map_case_mode.isVehicleVisibleFromPlayersTurret

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

## Relationships

- grinch.avatar_input_handler.grinch_map_case_mode.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode.List - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.List._gorg (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector2.set (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector2.flatDistTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector2.y (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector2.tuple (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector2.length (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector2.normalise (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector2.lengthSquared (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector2.distSqrTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector2.distTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector2.x (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector2.angle (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector2.isReference (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector2.cross2D (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector2.getVector (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector2.scale (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector2.setVector (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector2.list (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector2.setPitchYaw (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector2.signedAngle (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector2.flatDistSqrTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector2.dot (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.set (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.flatDistTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.distTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.pitch (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.distSqrTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.cross2D (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.scale (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.angle (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.setVector (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.yaw (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.getVector (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.isZero (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.lengthSquared (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.tuple (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.normalise (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.setPitchYaw (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.isReference (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.z (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.list (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.signedAngle (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.flatDistSqrTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.length (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.y (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.x (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector3.dot (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector4.set (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector4.flatDistTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector4.y (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector4.tuple (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector4.length (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector4.normalise (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector4.lengthSquared (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector4.distSqrTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector4.distTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector4.x (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector4.isReference (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector4.cross2D (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector4.getVector (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector4.scale (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector4.z (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector4.setVector (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector4.list (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector4.w (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector4.setPitchYaw (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector4.flatDistSqrTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.Vector4.dot (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode - **INHERITS** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode.handleKeyEvent (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode._getPreferedPositionOnQuit (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode.enable (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode.disable (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode._createCamera (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode.destroy (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode._getCameraDesiredShotPoint (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode._initCamera (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode - **IMPORTS** -> AvatarInputHandler.DynamicCameras.ArcadeCamera (Runtime module namespace reference)
- grinch.avatar_input_handler.grinch_map_case_mode - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- grinch.avatar_input_handler.grinch_map_case_mode.CollisionFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._DefaultStrikeSelector (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._VehiclesSelector (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector._intersected (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector.destroy (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector.tick (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector.processSelection (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode - **IMPORTS** -> AvatarInputHandler.cameras (Runtime module namespace reference)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchTurretStrikeSelector - **INHERITS** -> AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchTurretStrikeSelector - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.GrinchTurretStrikeSelector._validatePosition (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchTurretStrikeSelector - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.GrinchTurretStrikeSelector._isTerrain (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode - **IMPORTS** -> AvatarInputHandler.MapCaseMode (Runtime module namespace reference)
- grinch.avatar_input_handler.grinch_map_case_mode - **IMPORTS** -> AvatarInputHandler.AimingSystems (Runtime module namespace reference)
- grinch.avatar_input_handler.grinch_map_case_mode - **IMPORTS** -> math (Runtime module namespace reference)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle - **INHERITS** -> grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._isTargetInFrontOfTurret (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._getPointDistanceFromOffsetCenter (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._pickTarget (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._intersected (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._isTurretInCorrectRotation (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._validateVehicle (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle - **DECLARES_METHOD** -> grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle.processSelection (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode - **IMPORTS** -> BigWorld (Runtime module namespace reference)