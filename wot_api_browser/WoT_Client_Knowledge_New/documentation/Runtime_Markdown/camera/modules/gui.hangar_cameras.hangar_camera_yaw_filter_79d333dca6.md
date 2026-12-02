# gui.hangar_cameras.hangar_camera_yaw_filter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Camera and View
- **Identifier:** REPL://module/gui.hangar_cameras.hangar_camera_yaw_filter
- **Objects:** 7
- **Updated:** 2026-12-02 11:05:56

## Objects

### gui.hangar_cameras.hangar_camera_yaw_filter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/hangar_cameras/hangar_camera_yaw_filter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HangarCameraYawFilter", 
    "_EPS", 
    "math", 
    "math_utils"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_HangarCameraYawFilter__normalize", 
    "_HangarCameraYawFilter__refresh", 
    "getNextYaw", 
    "toLimit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter._HangarCameraYawFilter__normalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, angle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter._HangarCameraYawFilter__refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, angle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter.getNextYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentYaw, targetYaw, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter.toLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inAngle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_yaw_filter._EPS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.001

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

## Relationships

- gui.hangar_cameras.hangar_camera_yaw_filter - **IMPORTS** -> math (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter.getNextYaw (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter._HangarCameraYawFilter__refresh (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter._HangarCameraYawFilter__normalize (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_yaw_filter.HangarCameraYawFilter.toLimit (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_yaw_filter - **IMPORTS** -> math_utils (Runtime module namespace reference)