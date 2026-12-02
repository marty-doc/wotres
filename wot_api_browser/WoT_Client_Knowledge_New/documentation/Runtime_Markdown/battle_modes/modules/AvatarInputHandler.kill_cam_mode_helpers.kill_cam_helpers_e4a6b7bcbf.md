# AvatarInputHandler.kill_cam_mode_helpers.kill_cam_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/AvatarInputHandler.kill_cam_mode_helpers.kill_cam_helpers
- **Objects:** 5
- **Updated:** 2026-12-02 10:56:41

## Objects

### AvatarInputHandler.kill_cam_mode_helpers.kill_cam_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/kill_cam_mode_helpers/kill_cam_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "Math", 
    "_SHELL_TRAJECTORY_EPSILON_CAMERA", 
    "absolute_import", 
    "calculateSPGTrajectory", 
    "computeProjectileTrajectoryWithEnd", 
    "getMiddlePointWithOffset"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.kill_cam_mode_helpers.kill_cam_helpers._SHELL_TRAJECTORY_EPSILON_CAMERA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.03

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Ballistics and Shells, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.kill_cam_mode_helpers.kill_cam_helpers.calculateSPGTrajectory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (start, end, velocity, gravity)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_mode_helpers.kill_cam_helpers.computeProjectileTrajectoryWithEnd

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

wg_computeProjectileTrajectoryWithEnd(arg0: Vector3, arg1: Vector3, arg2: Vector3, arg3: Vector3, arg4: float) -> BW::ScriptList

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.kill_cam_mode_helpers.kill_cam_helpers.getMiddlePointWithOffset

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (points, direction, offset)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

## Relationships

- AvatarInputHandler.kill_cam_mode_helpers.kill_cam_helpers - **IMPORTS** -> Math (Runtime module namespace reference)