# AvatarInputHandler.steel_hunter_control_modes

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/AvatarInputHandler.steel_hunter_control_modes
- **Objects:** 58
- **Updated:** 2026-12-02 10:56:42

## Objects

### AvatarInputHandler.steel_hunter_control_modes

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/steel_hunter_control_modes.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "PostMortemControlMode", 
    "SHPostMortemControlMode", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 61, 
  "attribute_names": [
    "OBSERVE_VEH_DATA", 
    "_IS_POSTMORTEM_DELAY_ENABLED", 
    "_PostMortemControlMode__CAM_FLUENCY", 
    "_PostMortemControlMode__aimOffset", 
    "_PostMortemControlMode__canSwitchVehicle", 
    "_PostMortemControlMode__connectToArena", 
    "_PostMortemControlMode__disconnectFromArena", 
    "_PostMortemControlMode__doPreBind", 
    "_PostMortemControlMode__fakeSwitchToVehicle", 
    "_PostMortemControlMode__finishCameraTransition", 
    "_PostMortemControlMode__getCameraTransitionDuration", 
    "_PostMortemControlMode__getInitialVehicleID", 
    "_PostMortemControlMode__getValidVehicleID", 
    "_PostMortemControlMode__getVehicleMatrix", 
    "_PostMortemControlMode__handleVehicleChange", 
    "_PostMortemControlMode__hasCameraTransitionDuration", 
    "_PostMortemControlMode__isVehicleSwitchFailed", 
    "_PostMortemControlMode__onArenaVehicleKilled", 
    "_PostMortemControlMode__onPeriodChange", 
    "_PostMortemControlMode__onRespawnInfoUpdated", 
    "_PostMortemControlMode__onVehicleFeedbackReceived", 
    "_PostMortemControlMode__onVehicleLeaveWorld", 
    "_PostMortemControlMode__processRespawn", 
    "_PostMortemControlMode__resetSwitchType", 
    "_PostMortemControlMode__setCurrentVehicleID", 
    "_PostMortemControlMode__startPostmortemDelay", 
    "_PostMortemControlMode__switch", 
    "_PostMortemControlMode__switchToVehicle", 
    "_PostMortemControlMode__switchToViewpoint", 
    "_PostMortemControlMode__transitionToCurrentVehicle", 
    "_destroyPostmortemDelay", 
    "_isPostmortemDelayEnabled", 
    "_onMatrixBound", 
    "_onPostmortemDelayStart", 
    "_onPostmortemDelayStop", 
    "_switchToCtrlMode", 
    "aimingMode", 
    "altTargetMode", 
    "camera", 
    "create", 
    "curPostmortemDelay", 
    "curVehicleID", 
    "destroy", 
    "disable", 
    "enable", 
    "getIsPostmortemDelayEnabled", 
    "guiSessionProvider", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isEnabled", 
    "isSelfVehicle", 
    "onRecreateDevice", 
    "onSwitchViewpoint", 
    "prerequisites", 
    "selectPlayer", 
    "selectViewPoint", 
    "setGUIVisible", 
    "setIsPostmortemDelayEnabled"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.OBSERVE_VEH_DATA

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

OBSERVE_VEH_DATA(isAlive, level, type, vehicleName, playerName, isSquadMan, id, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__canSwitchVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__connectToArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__disconnectFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__doPreBind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__fakeSwitchToVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__finishCameraTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__getCameraTransitionDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sourceVehicleID, targetVehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__getInitialVehicleID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__getValidVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__getVehicleMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__handleVehicleChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__hasCameraTransitionDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__isVehicleSwitchFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__onArenaVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__onPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__onRespawnInfoUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__onVehicleLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__processRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__resetSwitchType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__setCurrentVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newVehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__startPostmortemDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__switch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__switchToVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__switchToViewpoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, toId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__transitionToCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._destroyPostmortemDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._isPostmortemDelayEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._onMatrixBound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStatic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._onPostmortemDelayStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, killerVehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._onPostmortemDelayStop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._switchToCtrlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.aimingMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.altTargetMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.curPostmortemDelay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.curVehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.getIsPostmortemDelayEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.isSelfVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.onSwitchViewpoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, cameraPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.selectPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.selectViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.setIsPostmortemDelayEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.SHPostMortemControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_isPostmortemDelayEnabled"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.PostMortemControlMode"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.steel_hunter_control_modes.SHPostMortemControlMode._isPostmortemDelayEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.steel_hunter_control_modes.SHPostMortemControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

## Relationships

- AvatarInputHandler.steel_hunter_control_modes.SHPostMortemControlMode - **INHERITS** -> AvatarInputHandler.control_modes.PostMortemControlMode (Runtime class __bases__)
- AvatarInputHandler.steel_hunter_control_modes.SHPostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.SHPostMortemControlMode._isPostmortemDelayEnabled (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **INHERITS** -> AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._onPostmortemDelayStart (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._switchToCtrlMode (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__connectToArena (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__getVehicleMatrix (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.selectViewPoint (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.selectPlayer (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__isVehicleSwitchFailed (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__switchToVehicle (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.isSelfVehicle (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__onVehicleFeedbackReceived (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.onSwitchViewpoint (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__switch (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__getValidVehicleID (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.create (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._destroyPostmortemDelay (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_PROPERTY** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.camera (Runtime property descriptor)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__handleVehicleChange (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__canSwitchVehicle (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__transitionToCurrentVehicle (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._onMatrixBound (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__finishCameraTransition (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__switchToViewpoint (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__resetSwitchType (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__setCurrentVehicleID (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__fakeSwitchToVehicle (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.OBSERVE_VEH_DATA (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._isPostmortemDelayEnabled (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.getIsPostmortemDelayEnabled (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__processRespawn (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__onRespawnInfoUpdated (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__onArenaVehicleKilled (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__onPeriodChange (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__getCameraTransitionDuration (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__startPostmortemDelay (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__disconnectFromArena (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__onVehicleLeaveWorld (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__hasCameraTransitionDuration (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.prerequisites (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_PROPERTY** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.altTargetMode (Runtime property descriptor)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._onPostmortemDelayStop (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__getInitialVehicleID (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.setIsPostmortemDelayEnabled (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_METHOD** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode._PostMortemControlMode__doPreBind (Runtime class dictionary)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_PROPERTY** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.curPostmortemDelay (Runtime property descriptor)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_PROPERTY** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.aimingMode (Runtime property descriptor)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_PROPERTY** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.curVehicleID (Runtime property descriptor)
- AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode - **DECLARES_PROPERTY** -> AvatarInputHandler.steel_hunter_control_modes.PostMortemControlMode.isEnabled (Runtime property descriptor)