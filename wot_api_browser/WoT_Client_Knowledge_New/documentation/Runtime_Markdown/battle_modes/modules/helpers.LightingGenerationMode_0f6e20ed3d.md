# helpers.LightingGenerationMode

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/helpers.LightingGenerationMode
- **Objects:** 35
- **Updated:** 2026-12-02 11:18:11

## Objects

### helpers.LightingGenerationMode

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/LightingGenerationMode.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "BigWorld", 
    "CameraTransform", 
    "FOV_ADJUST", 
    "FOV_MAX", 
    "FOV_MIN", 
    "GUI", 
    "Keys", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "MOUSE_TOGGLE_KEYS", 
    "MOVE_SPEED_ADJUST", 
    "MOVE_SPEED_MAX", 
    "MOVE_SPEED_POW", 
    "Math", 
    "PROFILE_CAMERA_TRANSFORMS_XML_NAME", 
    "ResMgr", 
    "SCRIPT_ARG_NAME", 
    "WWISE", 
    "_clampCameraTransformIdx", 
    "_clearGUI", 
    "_close", 
    "_displayGUI", 
    "_loadCameraTransforms", 
    "_offlineLoadCheck", 
    "_setCameraTransform", 
    "_startLightingGeneration", 
    "_tick", 
    "absolute_import", 
    "adjustFOV", 
    "adjustSpeed", 
    "enabled", 
    "g_cameraTransforms", 
    "g_curCameraTransform", 
    "g_currentMoveRate", 
    "g_enableCameraInput", 
    "g_gui", 
    "g_lightGenModeEnabled", 
    "game_mode_emulator", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "launch", 
    "math", 
    "onStartup", 
    "print_function", 
    "sys"
  ]
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode.CameraTransform

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "apply", 
    "matrix"
  ], 
  "bases": []
}

**Additional Topics:** Camera and View, Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode.CameraTransform.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.LightingGenerationMode.CameraTransform"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode.CameraTransform.matrix

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.LightingGenerationMode.CameraTransform"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode.FOV_ADJUST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.174532925199

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode.FOV_MAX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.79252680319

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode.FOV_MIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.174532925199

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Graphics and Rendering

### helpers.LightingGenerationMode.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode.MOVE_SPEED_ADJUST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering, Vehicle Physics and Movement

### helpers.LightingGenerationMode.MOVE_SPEED_MAX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

200.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering, Vehicle Physics and Movement

### helpers.LightingGenerationMode.MOVE_SPEED_POW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering, Vehicle Physics and Movement

### helpers.LightingGenerationMode.PROFILE_CAMERA_TRANSFORMS_XML_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/profile_camera_transforms.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode.SCRIPT_ARG_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lightingGen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode._clampCameraTransformIdx

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (val)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode._clearGUI

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode._close

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode._displayGUI

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode._loadCameraTransforms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode._offlineLoadCheck

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode._setCameraTransform

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode._startLightingGeneration

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode._tick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering, Timers and Scheduling

### helpers.LightingGenerationMode.adjustFOV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (diff)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode.adjustSpeed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (diff)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering, Vehicle Physics and Movement

### helpers.LightingGenerationMode.enabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode.g_curCameraTransform

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode.g_currentMoveRate

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode.g_enableCameraInput

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Controls and Input, Graphics and Rendering

### helpers.LightingGenerationMode.g_gui

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode.g_lightGenModeEnabled

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode.handleKeyEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Graphics and Rendering

### helpers.LightingGenerationMode.handleMouseEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Graphics and Rendering

### helpers.LightingGenerationMode.launch

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.LightingGenerationMode.onStartup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

## Relationships

- helpers.LightingGenerationMode - **IMPORTS** -> WWISE (Runtime module namespace reference)
- helpers.LightingGenerationMode - **IMPORTS** -> sys (Runtime module namespace reference)
- helpers.LightingGenerationMode - **IMPORTS** -> math (Runtime module namespace reference)
- helpers.LightingGenerationMode - **IMPORTS** -> Keys (Runtime module namespace reference)
- helpers.LightingGenerationMode - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- helpers.LightingGenerationMode - **IMPORTS** -> Math (Runtime module namespace reference)
- helpers.LightingGenerationMode - **IMPORTS** -> helpers.game_mode_emulator (Runtime module namespace reference)
- helpers.LightingGenerationMode.CameraTransform - **DECLARES_METHOD** -> helpers.LightingGenerationMode.CameraTransform.apply (Runtime class dictionary)
- helpers.LightingGenerationMode.CameraTransform - **DECLARES_METHOD** -> helpers.LightingGenerationMode.CameraTransform.matrix (Runtime class dictionary)
- helpers.LightingGenerationMode - **IMPORTS** -> GUI (Runtime module namespace reference)
- helpers.LightingGenerationMode - **IMPORTS** -> BigWorld (Runtime module namespace reference)