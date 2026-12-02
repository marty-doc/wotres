# AvatarInputHandler.DynamicCameras.prebattle_highlights_camera

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/AvatarInputHandler.DynamicCameras.prebattle_highlights_camera
- **Objects:** 81
- **Updated:** 2026-12-02 10:56:39

## Objects

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/DynamicCameras/prebattle_highlights_camera.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ActiveCameraComponent", 
    "BigWorld", 
    "CGF", 
    "CameraComponent", 
    "DofComponent", 
    "FovComponent", 
    "FovExtended", 
    "IBattleSessionProvider", 
    "INITIAL_CAMERA_INDEX", 
    "PBH_CAMERA_EVENTS", 
    "PREBATTLE_SEQUENCE_EVENT_NAMES", 
    "PrebattleHighlightsCamera", 
    "TANK_CAMERA_TEMPLATE", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getGlobalTagStorage", 
    "getSpaceID", 
    "logging", 
    "math", 
    "partial", 
    "sequenceSubscribe"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.ActiveCameraComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Entities and Components, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "fluency", 
    "name", 
    "rotationSensitivity", 
    "zoomSensitivity"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Entities and Components, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent.fluency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent"
}

**Additional Topics:** Entities and Components, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent"
}

**Additional Topics:** Entities and Components, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent.rotationSensitivity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent"
}

**Additional Topics:** Entities and Components, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent.zoomSensitivity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent"
}

**Additional Topics:** Entities and Components, Aiming and Accuracy, Camera and View, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "farDist", 
    "farStart", 
    "nearDist", 
    "nearStart"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Entities and Components, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent.farDist

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent"
}

**Additional Topics:** Entities and Components, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent.farStart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent"
}

**Additional Topics:** Entities and Components, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent.nearDist

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent"
}

**Additional Topics:** Entities and Components, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent.nearStart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent"
}

**Additional Topics:** Entities and Components, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Entities and Components, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovComponent.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovComponent"
}

**Additional Topics:** Entities and Components, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_FovExtended__getActualDefaultVerticalFov", 
    "_FovExtended__instance", 
    "_FovExtended__setEnabled", 
    "_FovExtended__setHorizontalFov", 
    "actualDefaultVerticalFov", 
    "arNormal", 
    "arWide", 
    "calculateVerticalFov", 
    "clampFov", 
    "enabled", 
    "getFovAbsoluteValue", 
    "horizontalFov", 
    "instance", 
    "refreshFov", 
    "resetFov", 
    "setFovByAbsoluteValue", 
    "setFovByMultiplier"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended._FovExtended__getActualDefaultVerticalFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended._FovExtended__setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended._FovExtended__setHorizontalFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.actualDefaultVerticalFov

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.calculateVerticalFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (horizontalFovValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.clampFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (fov)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.getFovAbsoluteValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.horizontalFov

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.instance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.refreshFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.resetFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.setFovByAbsoluteValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.setFovByMultiplier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Camera and View, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Controls and Input, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Camera and View, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Camera and View, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Camera and View, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Camera and View, Visual Effects, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.INITIAL_CAMERA_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PREBATTLE_SEQUENCE_EVENT_NAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ON_ANIMATION", 
    "ON_FOCUS_CAMERA_0", 
    "ON_FOCUS_CAMERA_1", 
    "ON_FOCUS_CAMERA_2", 
    "ON_PBH_ENDS", 
    "ON_PET_HIGHLIGHT_ANIM", 
    "ON_START_PBH_STAGE"
  ], 
  "bases": []
}

**Additional Topics:** Events and Handlers, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_PrebattleHighlightsCamera__applyCameraSettings", 
    "_PrebattleHighlightsCamera__getPBHCameraGo", 
    "_PrebattleHighlightsCamera__sessionProvider", 
    "_PrebattleHighlightsCamera__subscribeOnSeqEvents", 
    "_PrebattleHighlightsCamera__tryToChangeCamera", 
    "aimingSystem", 
    "disable", 
    "enable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera._PrebattleHighlightsCamera__applyCameraSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera._PrebattleHighlightsCamera__getPBHCameraGo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera._PrebattleHighlightsCamera__subscribeOnSeqEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera"
}

**Additional Topics:** Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera._PrebattleHighlightsCamera__tryToChangeCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera.aimingSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.TANK_CAMERA_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pbh_camera_{}_{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.getGlobalTagStorage

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

getGlobalTagStorage(spaceID: int) -> GenericComponents.GlobalTagStorage

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, BigWorld Engine, Camera and View, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.getSpaceID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.sequenceSubscribe

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

sequenceSubscribe(arg0: int, arg1: unicode, arg2: Callable[[], None]) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Camera and View, Client-Server Communication, Entities and Components

## Relationships

- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent.name (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent.fluency (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent.rotationSensitivity (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.CameraComponent.zoomSensitivity (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent.farDist (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent.nearStart (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent.farStart (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.DofComponent.nearDist (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.resetFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.setFovByMultiplier (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended._FovExtended__setHorizontalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended._FovExtended__getActualDefaultVerticalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.actualDefaultVerticalFov (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.clampFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.horizontalFov (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.setFovByAbsoluteValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.enabled (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.instance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.refreshFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended._FovExtended__setEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.calculateVerticalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovExtended.getFovAbsoluteValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.ActiveCameraComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera - **IMPORTS** -> logging (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera._PrebattleHighlightsCamera__getPBHCameraGo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera._PrebattleHighlightsCamera__applyCameraSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera._PrebattleHighlightsCamera__tryToChangeCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.PrebattleHighlightsCamera._PrebattleHighlightsCamera__subscribeOnSeqEvents (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera - **IMPORTS** -> CGF (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovComponent - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera.FovComponent.value (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.prebattle_highlights_camera - **IMPORTS** -> math (Runtime module namespace reference)