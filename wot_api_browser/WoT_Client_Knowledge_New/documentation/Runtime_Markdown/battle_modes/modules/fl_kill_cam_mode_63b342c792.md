# fl_kill_cam_mode

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/fl_kill_cam_mode
- **Objects:** 9
- **Updated:** 2026-12-02 10:58:57

## Objects

### fl_kill_cam_mode

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/fl_kill_cam_mode.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FLLookAtKillerMode", 
    "LookAtKillerMode", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### fl_kill_cam_mode.FLLookAtKillerMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_canSwitchToAllyVehicle"
  ], 
  "bases": [
    "AvatarInputHandler.kill_cam_modes.LookAtKillerMode"
  ]
}

**Additional Topics:** Equipment and Consumables

### fl_kill_cam_mode.FLLookAtKillerMode._canSwitchToAllyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fl_kill_cam_mode.FLLookAtKillerMode"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### fl_kill_cam_mode.LookAtKillerMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_LookAtKillerMode__handleCameraRotation", 
    "_LookAtKillerMode__handleLookAtKillerFlow", 
    "_LookAtKillerMode__startCameraRotation", 
    "_handleModeExecution", 
    "_leaveMode"
  ], 
  "bases": [
    "AvatarInputHandler.kill_cam_modes.KillModeBase"
  ]
}

**Additional Topics:** Equipment and Consumables

### fl_kill_cam_mode.LookAtKillerMode._LookAtKillerMode__handleCameraRotation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fl_kill_cam_mode.LookAtKillerMode"
}

**Additional Topics:** Camera and View, Equipment and Consumables

### fl_kill_cam_mode.LookAtKillerMode._LookAtKillerMode__handleLookAtKillerFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fl_kill_cam_mode.LookAtKillerMode"
}

**Additional Topics:** Equipment and Consumables

### fl_kill_cam_mode.LookAtKillerMode._LookAtKillerMode__startCameraRotation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, simAvailability)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fl_kill_cam_mode.LookAtKillerMode"
}

**Additional Topics:** Camera and View, Equipment and Consumables

### fl_kill_cam_mode.LookAtKillerMode._handleModeExecution

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fl_kill_cam_mode.LookAtKillerMode"
}

**Additional Topics:** Equipment and Consumables

### fl_kill_cam_mode.LookAtKillerMode._leaveMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fl_kill_cam_mode.LookAtKillerMode"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- fl_kill_cam_mode.FLLookAtKillerMode - **INHERITS** -> AvatarInputHandler.kill_cam_modes.LookAtKillerMode (Runtime class __bases__)
- fl_kill_cam_mode.FLLookAtKillerMode - **DECLARES_METHOD** -> fl_kill_cam_mode.FLLookAtKillerMode._canSwitchToAllyVehicle (Runtime class dictionary)
- fl_kill_cam_mode.LookAtKillerMode - **INHERITS** -> AvatarInputHandler.kill_cam_modes.KillModeBase (Runtime class __bases__)
- fl_kill_cam_mode.LookAtKillerMode - **DECLARES_METHOD** -> fl_kill_cam_mode.LookAtKillerMode._handleModeExecution (Runtime class dictionary)
- fl_kill_cam_mode.LookAtKillerMode - **DECLARES_METHOD** -> fl_kill_cam_mode.LookAtKillerMode._leaveMode (Runtime class dictionary)
- fl_kill_cam_mode.LookAtKillerMode - **DECLARES_METHOD** -> fl_kill_cam_mode.LookAtKillerMode._LookAtKillerMode__handleLookAtKillerFlow (Runtime class dictionary)
- fl_kill_cam_mode.LookAtKillerMode - **DECLARES_METHOD** -> fl_kill_cam_mode.LookAtKillerMode._LookAtKillerMode__startCameraRotation (Runtime class dictionary)
- fl_kill_cam_mode.LookAtKillerMode - **DECLARES_METHOD** -> fl_kill_cam_mode.LookAtKillerMode._LookAtKillerMode__handleCameraRotation (Runtime class dictionary)