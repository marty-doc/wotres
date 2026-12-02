# aih_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/aih_constants
- **Objects:** 19
- **Updated:** 2026-12-02 10:57:24

## Objects

### aih_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/aih_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "CHARGE_MARKER_STATE", 
    "CTRL_MODES", 
    "CTRL_MODE_NAME", 
    "CTRL_TYPE", 
    "DEFAULT_GUN_MARKER_STATE", 
    "GUN_MARKER_FLAG", 
    "GUN_MARKER_MIN_SIZE", 
    "GUN_MARKER_TYPE", 
    "GunMarkerState", 
    "MAP_CASE_MODES", 
    "Math", 
    "SHOT_RESULT", 
    "SPG_GUN_MARKER_ELEMENTS_COUNT", 
    "SPG_GUN_MARKER_ELEMENTS_RATE", 
    "SPG_GUN_MARKER_MAX_SIZE", 
    "SPG_GUN_MARKER_MIN_SIZE", 
    "SPG_GUN_MARKER_SCALE_RATE", 
    "STRATEGIC_CAMERA", 
    "ShakeReason", 
    "absolute_import", 
    "namedtuple", 
    "typing"
  ]
}

### aih_constants.CHARGE_MARKER_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DEFAULT", 
    "DIMMED", 
    "LEFT_ACTIVE", 
    "RIGHT_ACTIVE", 
    "VISIBLE"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

**Additional Topics:** Battle Interface and HUD

### aih_constants.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### aih_constants.CTRL_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEVELOPMENT", 
    "OPTIONAL", 
    "USUAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### aih_constants.DEFAULT_GUN_MARKER_STATE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "aih_constants.GunMarkerState"
}

**Additional Topics:** Aiming and Accuracy, Battle Interface and HUD

### aih_constants.GUN_MARKER_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ARTY_HIT_ENABLED", 
    "CLIENT_MODE_ENABLED", 
    "CONTROL_ENABLED", 
    "SERVER_MODE_ENABLED", 
    "UNDEFINED", 
    "VIDEO_MODE_ENABLED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Interface and HUD

### aih_constants.GUN_MARKER_MIN_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

32.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Aiming and Accuracy, Battle Interface and HUD

### aih_constants.GUN_MARKER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CLIENT", 
    "DUAL_ACC", 
    "SERVER", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Interface and HUD

### aih_constants.GunMarkerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "fromGunMarkerInfo"
  ], 
  "bases": [
    "aih_constants.GunMarkerState"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Interface and HUD, Turrets and Guns

### aih_constants.GunMarkerState.fromGunMarkerInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "aih_constants.GunMarkerState"
}

**Additional Topics:** Aiming and Accuracy, Battle Interface and HUD, Turrets and Guns

### aih_constants.SHOT_RESULT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "EMPTY", 
    "GREAT_PIERCED", 
    "LITTLE_PIERCED", 
    "NOT_PIERCED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### aih_constants.SPG_GUN_MARKER_ELEMENTS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

37

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Aiming and Accuracy, Battle Interface and HUD

### aih_constants.SPG_GUN_MARKER_ELEMENTS_RATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Aiming and Accuracy, Battle Interface and HUD

### aih_constants.SPG_GUN_MARKER_MAX_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Aiming and Accuracy, Battle Interface and HUD

### aih_constants.SPG_GUN_MARKER_MIN_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Aiming and Accuracy, Battle Interface and HUD

### aih_constants.SPG_GUN_MARKER_SCALE_RATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Aiming and Accuracy, Battle Interface and HUD

### aih_constants.STRATEGIC_CAMERA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AERIAL", 
    "DEFAULT", 
    "TRAJECTORY"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

**Additional Topics:** Camera and View

### aih_constants.ShakeReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "HIT", 
    "HIT_NO_DAMAGE", 
    "OWN_SHOT", 
    "OWN_SHOT_DELAYED", 
    "SPLASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### aih_constants.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- aih_constants.GUN_MARKER_FLAG - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- aih_constants.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- aih_constants.SHOT_RESULT - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- aih_constants.GunMarkerState - **INHERITS** -> aih_constants.GunMarkerState (Runtime class __bases__)
- aih_constants.GunMarkerState - **DECLARES_METHOD** -> aih_constants.GunMarkerState.fromGunMarkerInfo (Runtime class dictionary)
- aih_constants.CTRL_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- aih_constants - **IMPORTS** -> Math (Runtime module namespace reference)
- aih_constants.CHARGE_MARKER_STATE - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- aih_constants - **EXPOSES_RUNTIME_INSTANCE** -> aih_constants.GunMarkerState (Instance found in module global namespace)
- aih_constants.ShakeReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- aih_constants - **IMPORTS** -> typing (Runtime module namespace reference)
- aih_constants.STRATEGIC_CAMERA - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- aih_constants.GUN_MARKER_TYPE - **INHERITS** -> __builtin__.int (Runtime class __bases__)