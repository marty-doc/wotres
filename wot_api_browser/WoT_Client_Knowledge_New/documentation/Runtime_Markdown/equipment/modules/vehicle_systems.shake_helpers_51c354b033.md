# vehicle_systems.shake_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicle_systems.shake_helpers
- **Objects:** 6
- **Updated:** 2026-12-02 11:23:22

## Objects

### vehicle_systems.shake_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/shake_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BigWorld", 
    "Math", 
    "ShakeReason", 
    "TankNodeNames", 
    "absolute_import", 
    "shakeMultiGunPlayerDynamicCamera", 
    "shakeMultiGunsPlayerDynamicCamera", 
    "shakePlayerDynamicCamera", 
    "typing"
  ]
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.shake_helpers.ShakeReason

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

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.shake_helpers.TankNodeNames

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

**Additional Topics:** Vehicles, Platform and System Integration, XML and Game Configuration

### vehicle_systems.shake_helpers.shakeMultiGunPlayerDynamicCamera

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Platform and System Integration, Vehicles

### vehicle_systems.shake_helpers.shakeMultiGunsPlayerDynamicCamera

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Platform and System Integration, Vehicles

### vehicle_systems.shake_helpers.shakePlayerDynamicCamera

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Platform and System Integration, Vehicles

## Relationships

- vehicle_systems.shake_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicle_systems.shake_helpers.ShakeReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.shake_helpers - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- vehicle_systems.shake_helpers.TankNodeNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.shake_helpers - **IMPORTS** -> Math (Runtime module namespace reference)