# gui.Scaleform.daapi.view.battle.shared.markers2d.markers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.markers2d.markers
- **Objects:** 62
- **Updated:** 2026-12-02 11:00:48

## Objects

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "AreaMarker", 
    "BaseMarker", 
    "Enum", 
    "Event", 
    "GUI", 
    "HIDDEN_VEHICLE_OFFSET", 
    "INVALID_TARGET_ID", 
    "LocationMarker", 
    "Marker", 
    "MarkerType", 
    "Math", 
    "ReplyStateForMarker", 
    "TankNodeNames", 
    "VehicleMarker", 
    "VehicleTargetMarker", 
    "absolute_import", 
    "getLocalAimPoint"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getBCMarkerType", 
    "getTargetID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker.getBCMarkerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker.getTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getActiveCommandID", 
    "getBoundCheckEnabled", 
    "getOwningTeam", 
    "setActiveCommandID", 
    "setBoundCheckEnabled", 
    "setOwningTeam"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.getActiveCommandID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.getBoundCheckEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.getOwningTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.setActiveCommandID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commandID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.setBoundCheckEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.setOwningTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, owningTeam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Enum"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Enum"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.INVALID_TARGET_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.LocationMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getMarkerSubtype", 
    "getPosition"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.LocationMarker.getMarkerSubtype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.LocationMarker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.LocationMarker.getPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.LocationMarker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "destroy", 
    "getActiveCommandID", 
    "getIsReplied", 
    "getIsRepliedByPlayer", 
    "getIsSticky", 
    "getMarkerID", 
    "getReplyCount", 
    "getState", 
    "isActive", 
    "setActive", 
    "setIsReplied", 
    "setIsRepliedByPlayer", 
    "setIsSticky", 
    "setReplyCount", 
    "setState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getActiveCommandID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getIsReplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getIsRepliedByPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getIsSticky

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getMarkerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getReplyCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setIsReplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setIsRepliedByPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setIsSticky

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSticky)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setReplyCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, replyCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.MarkerType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BASE_MARKER_TYPE", 
    "HEADQUARTER_MARKER_TYPE", 
    "INVALID_MARKER_TYPE", 
    "LOCATION_MARKER_TYPE", 
    "NON_INTERACTIVE", 
    "TARGET_POINT_MARKER_TYPE", 
    "VEHICLE_MARKER_TYPE", 
    "ZONE_MARKER_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getEnumValueByName"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.MarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.MarkerType"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.MarkerType.getEnumValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (markerTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.MarkerType"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.ReplyStateForMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CREATE_STATE", 
    "NO_ACTION", 
    "REPLIED_ALLY_STATE", 
    "REPLIED_ME_STATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.ReplyStateForMarker._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.ReplyStateForMarker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.TankNodeNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "CHASSIS_MID_TRAIL", 
    "GUI", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL_FIRE_1", 
    "HULL_SWINGING", 
    "TRACK_LEFT_FRONT", 
    "TRACK_LEFT_MID", 
    "TRACK_LEFT_REAR", 
    "TRACK_LEFT_UP_FRONT", 
    "TRACK_LEFT_UP_REAR", 
    "TRACK_RIGHT_FRONT", 
    "TRACK_RIGHT_MID", 
    "TRACK_RIGHT_REAR", 
    "TRACK_RIGHT_UP_FRONT", 
    "TRACK_RIGHT_UP_REAR", 
    "TURRET_JOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_VehicleMarker__onModelChanged", 
    "_calculateGuiOffset", 
    "attach", 
    "destroy", 
    "detach", 
    "fetchMatrixProvider", 
    "getActionState", 
    "getHealth", 
    "getIsActionMarkerActive", 
    "getIsPlayerTeam", 
    "getMatrixProvider", 
    "getVehicleEntity", 
    "getVehicleID", 
    "isAlive", 
    "isSpeaking", 
    "setActionState", 
    "setIsActionMarkerActive", 
    "setSpeaking"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
  ]
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker._VehicleMarker__onModelChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker._calculateGuiOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vProxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.attach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vProxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.detach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.fetchMatrixProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vProxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getActionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getIsActionMarkerActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getIsPlayerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getMatrixProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker"
}

**Additional Topics:** Entities and Components, Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.isSpeaking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.setActionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.setIsActionMarkerActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.setSpeaking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speaking)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleTargetMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "fetchMatrixProvider"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleTargetMarker.fetchMatrixProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vProxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleTargetMarker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.getLocalAimPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.isAlive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getIsPlayerTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.fetchMatrixProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.isSpeaking (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.detach (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getIsActionMarkerActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.setIsActionMarkerActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getActionState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getMatrixProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.setSpeaking (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.attach (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker._calculateGuiOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker._VehicleMarker__onModelChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.setActionState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getVehicleEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.ReplyStateForMarker - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.ReplyStateForMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.ReplyStateForMarker._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.LocationMarker - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.LocationMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.LocationMarker.getMarkerSubtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.LocationMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.LocationMarker.getPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers - **IMPORTS** -> GUI (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Enum - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Enum._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Enum - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Enum._convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.setActiveCommandID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.getActiveCommandID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.getOwningTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.setBoundCheckEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.getBoundCheckEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.setOwningTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker.getBCMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker.getTargetID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.MarkerType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.MarkerType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.MarkerType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.MarkerType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.MarkerType.getEnumValueByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.TankNodeNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getIsRepliedByPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getIsSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setIsSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getIsReplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setIsRepliedByPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setIsReplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setReplyCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getReplyCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getActiveCommandID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getMarkerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleTargetMarker - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleTargetMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleTargetMarker.fetchMatrixProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers - **IMPORTS** -> Math (Runtime module namespace reference)