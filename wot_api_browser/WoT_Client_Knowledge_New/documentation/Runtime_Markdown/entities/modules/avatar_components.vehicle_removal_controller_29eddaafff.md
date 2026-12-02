# avatar_components.vehicle_removal_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/avatar_components.vehicle_removal_controller
- **Objects:** 42
- **Updated:** 2026-12-02 10:57:28

## Objects

### avatar_components.vehicle_removal_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/avatar_components/vehicle_removal_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "IBattleSessionProvider", 
    "VehicleRemovalController", 
    "absolute_import", 
    "dependency", 
    "uniprof"
  ]
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider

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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.VehicleRemovalController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "handleKey", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "removeVehicle", 
    "sessionProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.vehicle_removal_controller.VehicleRemovalController.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.VehicleRemovalController"
}

### avatar_components.vehicle_removal_controller.VehicleRemovalController.onBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.VehicleRemovalController"
}

### avatar_components.vehicle_removal_controller.VehicleRemovalController.onBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.VehicleRemovalController"
}

### avatar_components.vehicle_removal_controller.VehicleRemovalController.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_removal_controller.VehicleRemovalController"
}

## Relationships

- avatar_components.vehicle_removal_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- avatar_components.vehicle_removal_controller - **IMPORTS** -> helpers.uniprof (Runtime module namespace reference)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.start (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.exit (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.stop (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.shared (Runtime property descriptor)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.VehicleRemovalController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_components.vehicle_removal_controller.VehicleRemovalController - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.VehicleRemovalController.onBecomePlayer (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.VehicleRemovalController - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.VehicleRemovalController.handleKey (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.VehicleRemovalController - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.VehicleRemovalController.onBecomeNonPlayer (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.VehicleRemovalController - **DECLARES_METHOD** -> avatar_components.vehicle_removal_controller.VehicleRemovalController.removeVehicle (Runtime class dictionary)
- avatar_components.vehicle_removal_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)