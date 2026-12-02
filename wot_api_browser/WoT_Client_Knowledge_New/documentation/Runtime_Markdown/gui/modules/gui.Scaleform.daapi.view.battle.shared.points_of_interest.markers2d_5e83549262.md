# gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d
- **Objects:** 45
- **Updated:** 2026-12-02 11:00:51

## Objects

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/points_of_interest/markers2d.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "Math", 
    "POI_STATUS_UI_MAPPING", 
    "POI_TYPE_UI_MAPPING", 
    "PoiStateComponent", 
    "PoiStateUpdateMask", 
    "PoiStatus", 
    "PointsOfInterestListener", 
    "PointsOfInterestPlugin", 
    "_POI_MARKER_BOUNDS", 
    "_POI_MARKER_BOUNDS_MIN_SCALE", 
    "_POI_MARKER_CULL_DISTANCE", 
    "_POI_MARKER_INNER_BOUNDS", 
    "_POI_MARKER_MIN_SCALE", 
    "_POI_MARKER_POSITION_OFFSET", 
    "_POI_MARKER_SYMBOL", 
    "_logger", 
    "absolute_import", 
    "getPoiCooldownProgress", 
    "logging", 
    "plugins", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_invader", 
    "_progress", 
    "_status", 
    "_updatedFields", 
    "id", 
    "invader", 
    "progress", 
    "resetUpdatedFields", 
    "status", 
    "type", 
    "updatedFields"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent.invader

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent.resetUpdatedFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent.updatedFields

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateUpdateMask

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ALL", 
    "INVADER", 
    "NONE", 
    "PROGRESS", 
    "STATUS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateUpdateMask._member_type_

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
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateUpdateMask"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ACTIVE", 
    "CAPTURING", 
    "COOLDOWN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStatus._member_type_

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
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStatus"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_poiStateQuery", 
    "_poiStateSystem", 
    "_poiVehicleState", 
    "_registerPoiListener", 
    "_unregisterPoiListener", 
    "onPoiAdded", 
    "onPoiEntered", 
    "onPoiLeft", 
    "onPoiRemoved", 
    "onProcessPoi"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener._poiStateQuery

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener._poiStateSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener._poiVehicleState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener._registerPoiListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener._unregisterPoiListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener.onPoiAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener.onPoiEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener.onPoiLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener.onPoiRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener.onProcessPoi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_PointsOfInterestPlugin__destroyMarkers", 
    "_PointsOfInterestPlugin__initMarkers", 
    "_PointsOfInterestPlugin__isMarkerActive", 
    "_PointsOfInterestPlugin__onBattleSessionStop", 
    "_PointsOfInterestPlugin__setPoiMarkerVisibility", 
    "_PointsOfInterestPlugin__updateCooldownProgress", 
    "_PointsOfInterestPlugin__updateProgress", 
    "_PointsOfInterestPlugin__updateStatus", 
    "_PointsOfInterestPlugin__updateTeam", 
    "_PointsOfInterestPlugin__updateType", 
    "onPoiAdded", 
    "onPoiEntered", 
    "onPoiLeft", 
    "onPoiRemoved", 
    "onProcessPoi", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
    "points_of_interest.mixins.PointsOfInterestListener"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__destroyMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__initMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__isMarkerActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__onBattleSessionStop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__setPoiMarkerVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiID, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__updateCooldownProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, poiState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, poiState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__updateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, poiState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__updateTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, poiState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__updateType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.onPoiAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.onPoiEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.onPoiLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.onPoiRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.onProcessPoi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d._POI_MARKER_CULL_DISTANCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1800

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d._POI_MARKER_MIN_SCALE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

53

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d._POI_MARKER_SYMBOL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

PointOfInterestMarkerUI

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d._logger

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

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.getPoiCooldownProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (poiState)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin - **INHERITS** -> points_of_interest.mixins.PointsOfInterestListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__initMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__updateType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__updateProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.onProcessPoi (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__setPoiMarkerVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__updateTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.onPoiAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__onBattleSessionStop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.onPoiRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.onPoiEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__updateCooldownProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__isMarkerActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__destroyMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__updateStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.onPoiLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent.status (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent.invader (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent.resetUpdatedFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent.updatedFields (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent.progress (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateUpdateMask - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateUpdateMask - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateUpdateMask._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener.onPoiAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener._poiVehicleState (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener._registerPoiListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener._unregisterPoiListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener.onPoiRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener.onPoiEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener._poiStateSystem (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener.onProcessPoi (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener.onPoiLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener._poiStateQuery (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStatus - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStatus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStatus._member_type_ (Runtime class dictionary)