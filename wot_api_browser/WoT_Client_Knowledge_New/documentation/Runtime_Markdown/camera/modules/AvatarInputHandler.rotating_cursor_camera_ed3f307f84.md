# AvatarInputHandler.rotating_cursor_camera

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Camera and View
- **Identifier:** REPL://module/AvatarInputHandler.rotating_cursor_camera
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:42

## Objects

### AvatarInputHandler.rotating_cursor_camera

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/rotating_cursor_camera.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "RotatingCoursorCamera", 
    "absolute_import", 
    "math", 
    "math_utils"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_RotatingCoursorCamera__createCamera", 
    "aimingSystem", 
    "clampDistance", 
    "destroy", 
    "handleMouseEvent", 
    "move", 
    "pivotDistance", 
    "setup", 
    "sourceMatrix"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera._RotatingCoursorCamera__createCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera.aimingSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera.clampDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera.move

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rotations, distance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera.pivotDistance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera.setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetPosition, initialRotations, distanceToTarget)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera.sourceMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

## Relationships

- AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera - **DECLARES_METHOD** -> AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera.setup (Runtime class dictionary)
- AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera - **DECLARES_METHOD** -> AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera.move (Runtime class dictionary)
- AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera - **DECLARES_METHOD** -> AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera.sourceMatrix (Runtime property descriptor)
- AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera - **DECLARES_METHOD** -> AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera._RotatingCoursorCamera__createCamera (Runtime class dictionary)
- AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera.pivotDistance (Runtime property descriptor)
- AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera - **DECLARES_METHOD** -> AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera - **DECLARES_METHOD** -> AvatarInputHandler.rotating_cursor_camera.RotatingCoursorCamera.clampDistance (Runtime class dictionary)
- AvatarInputHandler.rotating_cursor_camera - **IMPORTS** -> math_utils (Runtime module namespace reference)
- AvatarInputHandler.rotating_cursor_camera - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AvatarInputHandler.rotating_cursor_camera - **IMPORTS** -> math (Runtime module namespace reference)