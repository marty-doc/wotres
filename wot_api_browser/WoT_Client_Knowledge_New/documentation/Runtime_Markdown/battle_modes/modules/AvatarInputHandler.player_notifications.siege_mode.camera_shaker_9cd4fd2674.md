# AvatarInputHandler.player_notifications.siege_mode.camera_shaker

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/AvatarInputHandler.player_notifications.siege_mode.camera_shaker
- **Objects:** 8
- **Updated:** 2026-12-02 10:56:42

## Objects

### AvatarInputHandler.player_notifications.siege_mode.camera_shaker

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/player_notifications/siege_mode/camera_shaker.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "Math", 
    "SiegeModeCameraShaker", 
    "TankNodeNames", 
    "VEHICLE_SIEGE_STATE", 
    "absolute_import"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.camera_shaker.SiegeModeCameraShaker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "SIEGE_CAMERA_IMPULSE", 
    "shake"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.camera_shaker.SiegeModeCameraShaker.shake

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_, newState, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.camera_shaker.SiegeModeCameraShaker"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.camera_shaker.TankNodeNames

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

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE.getMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

## Relationships

- AvatarInputHandler.player_notifications.siege_mode.camera_shaker - **IMPORTS** -> Math (Runtime module namespace reference)
- AvatarInputHandler.player_notifications.siege_mode.camera_shaker.SiegeModeCameraShaker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.camera_shaker.SiegeModeCameraShaker - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.camera_shaker.SiegeModeCameraShaker.shake (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.camera_shaker.TankNodeNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> AvatarInputHandler.player_notifications.siege_mode.camera_shaker.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.camera_shaker - **IMPORTS** -> BigWorld (Runtime module namespace reference)