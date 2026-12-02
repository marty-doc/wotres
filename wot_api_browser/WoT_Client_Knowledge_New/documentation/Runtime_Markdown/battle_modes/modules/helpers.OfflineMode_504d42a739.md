# helpers.OfflineMode

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/helpers.OfflineMode
- **Objects:** 34
- **Updated:** 2026-12-02 11:18:11

## Objects

### helpers.OfflineMode

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/OfflineMode.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "BigWorld", 
    "CAMERAS_XML_NAME", 
    "CameraTransform", 
    "FOV_ADJUST", 
    "FOV_MAX", 
    "FOV_MIN", 
    "GUI", 
    "INSTRUCTIONS", 
    "Keys", 
    "MOUSE_TOGGLE_KEYS", 
    "MOVE_SPEED_ADJUST", 
    "MOVE_SPEED_MAX", 
    "MOVE_SPEED_POW", 
    "Math", 
    "ResMgr", 
    "SPACE_LOAD_EPS", 
    "WWISE", 
    "_addCameraTransform", 
    "_clampCameraTransformIdx", 
    "_clearGUI", 
    "_displayGUI", 
    "_loadCameraTransforms", 
    "_logger", 
    "_offlineLoadCheck", 
    "_saveCameraTransforms", 
    "_setCameraTransform", 
    "absolute_import", 
    "adjustFOV", 
    "adjustSpeed", 
    "enabled", 
    "g_cameraTransforms", 
    "g_curCameraTransform", 
    "g_currentMoveRate", 
    "g_gui", 
    "g_offlineModeEnabled", 
    "g_offlineModeSpaceLoaded", 
    "game_mode_emulator", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isSpaceLoaded", 
    "launch", 
    "logging", 
    "math", 
    "onStartup", 
    "print_function", 
    "sys"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.OfflineMode.CameraTransform

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "apply", 
    "matrix"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables

### helpers.OfflineMode.CameraTransform.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.OfflineMode.CameraTransform"
}

**Additional Topics:** Camera and View, Equipment and Consumables

### helpers.OfflineMode.CameraTransform.matrix

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.OfflineMode.CameraTransform"
}

**Additional Topics:** Camera and View, Equipment and Consumables

### helpers.OfflineMode.FOV_ADJUST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.174532925199

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### helpers.OfflineMode.FOV_MAX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.79252680319

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### helpers.OfflineMode.FOV_MIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.174532925199

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### helpers.OfflineMode.INSTRUCTIONS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**


WSAD: move camera
Numpad +/-: adjust FOV
Mouse Wheel: adjust speed
Escape: toggle mouse mode
F: toggle camera freeze mode
R: add new camera view point
0-7: change camera view point
N: move to previou

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### helpers.OfflineMode.MOVE_SPEED_ADJUST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### helpers.OfflineMode.MOVE_SPEED_MAX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

200.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### helpers.OfflineMode.MOVE_SPEED_POW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### helpers.OfflineMode.SPACE_LOAD_EPS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0001

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### helpers.OfflineMode._addCameraTransform

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Equipment and Consumables

### helpers.OfflineMode._clampCameraTransformIdx

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (val)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Equipment and Consumables

### helpers.OfflineMode._clearGUI

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.OfflineMode._displayGUI

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.OfflineMode._loadCameraTransforms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Equipment and Consumables

### helpers.OfflineMode._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### helpers.OfflineMode._offlineLoadCheck

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.OfflineMode._saveCameraTransforms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Equipment and Consumables

### helpers.OfflineMode._setCameraTransform

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Equipment and Consumables

### helpers.OfflineMode.adjustFOV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (diff)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.OfflineMode.adjustSpeed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (diff)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### helpers.OfflineMode.enabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.OfflineMode.g_curCameraTransform

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Camera and View, Equipment and Consumables

### helpers.OfflineMode.g_currentMoveRate

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### helpers.OfflineMode.g_gui

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Equipment and Consumables

### helpers.OfflineMode.g_offlineModeEnabled

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### helpers.OfflineMode.g_offlineModeSpaceLoaded

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### helpers.OfflineMode.handleKeyEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### helpers.OfflineMode.handleMouseEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### helpers.OfflineMode.isSpaceLoaded

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.OfflineMode.launch

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.OfflineMode.onStartup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- helpers.OfflineMode - **IMPORTS** -> GUI (Runtime module namespace reference)
- helpers.OfflineMode.CameraTransform - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.OfflineMode.CameraTransform - **DECLARES_METHOD** -> helpers.OfflineMode.CameraTransform.matrix (Runtime class dictionary)
- helpers.OfflineMode.CameraTransform - **DECLARES_METHOD** -> helpers.OfflineMode.CameraTransform.apply (Runtime class dictionary)
- helpers.OfflineMode - **IMPORTS** -> Math (Runtime module namespace reference)
- helpers.OfflineMode - **IMPORTS** -> Keys (Runtime module namespace reference)
- helpers.OfflineMode - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- helpers.OfflineMode - **IMPORTS** -> math (Runtime module namespace reference)
- helpers.OfflineMode - **IMPORTS** -> WWISE (Runtime module namespace reference)
- helpers.OfflineMode - **IMPORTS** -> sys (Runtime module namespace reference)
- helpers.OfflineMode - **IMPORTS** -> logging (Runtime module namespace reference)
- helpers.OfflineMode - **IMPORTS** -> helpers.game_mode_emulator (Runtime module namespace reference)
- helpers.OfflineMode - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- helpers.OfflineMode - **IMPORTS** -> BigWorld (Runtime module namespace reference)