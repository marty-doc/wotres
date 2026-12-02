# gui.hangar_cameras

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Camera and View
- **Identifier:** REPL://module/gui.hangar_cameras
- **Objects:** 7
- **Updated:** 2026-12-02 11:05:55

## Objects

### gui.hangar_cameras

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/hangar_cameras/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "IHangarCameraSounds", 
    "c11n_hangar_camera_manager", 
    "getHangarCamerasConfig", 
    "hangar_camera_common", 
    "hangar_camera_flyby", 
    "hangar_camera_idle", 
    "hangar_camera_parallax", 
    "hangar_camera_settings_listener", 
    "hangar_camera_sounds", 
    "hangar_camera_yaw_filter", 
    "hangar_space_listener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.IHangarCameraSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "fini", 
    "init", 
    "playMotionToMain", 
    "playMotionToObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.IHangarCameraSounds.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.IHangarCameraSounds"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.IHangarCameraSounds.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.IHangarCameraSounds"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.IHangarCameraSounds.playMotionToMain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.IHangarCameraSounds"
}

**Additional Topics:** Animation, Sound and Audio, Equipment and Consumables, User Interface

### gui.hangar_cameras.IHangarCameraSounds.playMotionToObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.IHangarCameraSounds"
}

**Additional Topics:** Animation, Sound and Audio, Equipment and Consumables, User Interface

### gui.hangar_cameras.getHangarCamerasConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

## Relationships

- gui.hangar_cameras - **IMPORTS** -> gui.hangar_cameras.c11n_hangar_camera_manager (Runtime module namespace reference)
- gui.hangar_cameras - **IMPORTS** -> gui.hangar_cameras.hangar_camera_flyby (Runtime module namespace reference)
- gui.hangar_cameras - **IMPORTS** -> gui.hangar_cameras.hangar_camera_parallax (Runtime module namespace reference)
- gui.hangar_cameras - **IMPORTS** -> gui.hangar_cameras.hangar_camera_settings_listener (Runtime module namespace reference)
- gui.hangar_cameras.IHangarCameraSounds - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.IHangarCameraSounds - **DECLARES_METHOD** -> gui.hangar_cameras.IHangarCameraSounds.fini (Runtime class dictionary)
- gui.hangar_cameras.IHangarCameraSounds - **DECLARES_METHOD** -> gui.hangar_cameras.IHangarCameraSounds.init (Runtime class dictionary)
- gui.hangar_cameras.IHangarCameraSounds - **DECLARES_METHOD** -> gui.hangar_cameras.IHangarCameraSounds.playMotionToObject (Runtime class dictionary)
- gui.hangar_cameras.IHangarCameraSounds - **DECLARES_METHOD** -> gui.hangar_cameras.IHangarCameraSounds.playMotionToMain (Runtime class dictionary)
- gui.hangar_cameras - **IMPORTS** -> gui.hangar_cameras.hangar_camera_idle (Runtime module namespace reference)
- gui.hangar_cameras - **IMPORTS** -> gui.hangar_cameras.hangar_camera_sounds (Runtime module namespace reference)
- gui.hangar_cameras - **IMPORTS** -> gui.hangar_cameras.hangar_camera_yaw_filter (Runtime module namespace reference)
- gui.hangar_cameras - **IMPORTS** -> gui.hangar_cameras.hangar_camera_common (Runtime module namespace reference)
- gui.hangar_cameras - **IMPORTS** -> gui.hangar_cameras.hangar_space_listener (Runtime module namespace reference)