# gui.hangar_cameras.hangar_camera_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Camera and View
- **Identifier:** REPL://module/gui.hangar_cameras.hangar_camera_common
- **Objects:** 9
- **Updated:** 2026-12-02 11:05:56

## Objects

### gui.hangar_cameras.hangar_camera_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/hangar_cameras/hangar_camera_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CameraDistanceModes", 
    "CameraMovementStates", 
    "CameraRelatedEvents", 
    "Enum", 
    "HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_common.CameraDistanceModes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CUSTOM", 
    "DEFAULT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_common.CameraDistanceModes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_common.CameraDistanceModes"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_common.CameraMovementStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FROM_OBJECT", 
    "MOVING_TO_OBJECT", 
    "ON_OBJECT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicle Physics and Movement

### gui.hangar_cameras.hangar_camera_common.CameraRelatedEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_common.Enum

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_common.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_common.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_common.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_common.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_common.HasCtxEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

## Relationships

- gui.hangar_cameras.hangar_camera_common.CameraDistanceModes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_common.CameraDistanceModes - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_common.CameraDistanceModes._member_type_ (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_common.CameraRelatedEvents - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_common.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_common.Enum - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_common.Enum._member_type_ (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_common.Enum - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_common.Enum._convert (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_common.CameraMovementStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_common.HasCtxEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)