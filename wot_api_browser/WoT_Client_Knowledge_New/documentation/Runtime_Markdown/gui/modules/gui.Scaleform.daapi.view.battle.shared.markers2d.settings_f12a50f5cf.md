# gui.Scaleform.daapi.view.battle.shared.markers2d.settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.markers2d.settings
- **Objects:** 36
- **Updated:** 2026-12-02 11:00:49

## Objects

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CommonMarkerType", 
    "DamageType", 
    "EVENT_BUS_SCOPE", 
    "IntEnum", 
    "MARKERS_COLOR_SCHEME_PREFIX", 
    "MARKER_POSITION_ADJUSTMENT", 
    "MARKER_SYMBOL_NAME", 
    "SCOPE", 
    "Vector3", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.CommonMarkerType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BASE", 
    "FRONTLINE_BASE", 
    "FRONTLINE_HEADQUARTER", 
    "FRONTLINE_WARNING", 
    "FRONTLINE_WAYPOINT", 
    "LOCATION", 
    "NORMAL", 
    "TARGET_POINT", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.CommonMarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.CommonMarkerType"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.DamageType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FROM_OTHER", 
    "FROM_PLAYER", 
    "FROM_SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.IntEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.IntEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.IntEnum"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.MARKERS_COLOR_SCHEME_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vm_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.MARKER_SYMBOL_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ATTENTION_MARKER", 
    "EQUIPMENT_MARKER", 
    "FLAG_MARKER", 
    "HEADQUARTER_TYPE", 
    "LOCATION_MARKER", 
    "NAVIGATION_MARKER", 
    "SAFE_ZONE_MARKER", 
    "SECTOR_BASE_TYPE", 
    "SECTOR_WARNING_MARKER", 
    "SHOOTING_MARKER", 
    "STATIC_ARTY_MARKER", 
    "STATIC_OBJECT_MARKER", 
    "STEP_REPAIR_MARKER_TYPE", 
    "TARGET_MARKER", 
    "TARGET_POINT_MARKER", 
    "UNSPOTTED_MARKER_HIT", 
    "VEHICLE_MARKER", 
    "WAYPOINT_MARKER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.SCOPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3"
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.MARKER_SYMBOL_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.DamageType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.set (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.flatDistTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.distTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.pitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.distSqrTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.cross2D (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.scale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.angle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.setVector (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.yaw (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.getVector (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.isZero (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.lengthSquared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.tuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.normalise (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.setPitchYaw (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.isReference (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.z (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.list (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.signedAngle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.flatDistSqrTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.length (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.y (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.x (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3 - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.Vector3.dot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.CommonMarkerType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.CommonMarkerType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.CommonMarkerType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.IntEnum - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings.IntEnum._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.settings.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)