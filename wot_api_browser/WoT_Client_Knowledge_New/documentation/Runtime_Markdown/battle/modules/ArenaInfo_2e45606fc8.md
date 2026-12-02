# ArenaInfo

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/ArenaInfo
- **Objects:** 45
- **Updated:** 2026-12-02 10:56:36

## Objects

### ArenaInfo

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ArenaInfo.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_INFO_COMPONENTS", 
    "ArenaInfo", 
    "BWEntitiyComponentTracker", 
    "BigWorld", 
    "IBattleSessionProvider", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables

### ArenaInfo.ArenaInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "onEnterWorld", 
    "onLeaveWorld", 
    "sessionProvider", 
    "set_planeTrajectory", 
    "showCarpetBombing"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "cgf_script.entity_dyn_components.BWEntitiyComponentTracker"
  ]
}

**Additional Topics:** Equipment and Consumables

### ArenaInfo.ArenaInfo.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.ArenaInfo"
}

**Additional Topics:** Equipment and Consumables

### ArenaInfo.ArenaInfo.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.ArenaInfo"
}

**Additional Topics:** Equipment and Consumables

### ArenaInfo.ArenaInfo.set_planeTrajectory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.ArenaInfo"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ArenaInfo.ArenaInfo.showCarpetBombing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentID, position, hittingDirection, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.ArenaInfo"
}

**Additional Topics:** Equipment and Consumables

### ArenaInfo.BWEntitiyComponentTracker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### ArenaInfo.BWEntitiyComponentTracker.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.BWEntitiyComponentTracker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### ArenaInfo.BWEntitiyComponentTracker.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.BWEntitiyComponentTracker"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### ArenaInfo.IBattleSessionProvider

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

**Additional Topics:** Equipment and Consumables

### ArenaInfo.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### ArenaInfo.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### ArenaInfo.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### ArenaInfo.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### ArenaInfo.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### ArenaInfo.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### ArenaInfo.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### ArenaInfo.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### ArenaInfo.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### ArenaInfo.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### ArenaInfo.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### ArenaInfo.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Social Features and Communication

### ArenaInfo.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### ArenaInfo.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### ArenaInfo.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### ArenaInfo.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### ArenaInfo.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### ArenaInfo.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### ArenaInfo.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### ArenaInfo.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### ArenaInfo.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### ArenaInfo.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### ArenaInfo.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### ArenaInfo.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### ArenaInfo.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### ArenaInfo.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### ArenaInfo.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### ArenaInfo.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### ArenaInfo.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### ArenaInfo.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### ArenaInfo.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### ArenaInfo.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### ArenaInfo.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### ArenaInfo.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### ArenaInfo.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfo.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

## Relationships

- ArenaInfo.ArenaInfo - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- ArenaInfo.ArenaInfo - **INHERITS** -> cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- ArenaInfo.ArenaInfo - **DECLARES_METHOD** -> ArenaInfo.ArenaInfo.set_planeTrajectory (Runtime class dictionary)
- ArenaInfo.ArenaInfo - **DECLARES_METHOD** -> ArenaInfo.ArenaInfo.onLeaveWorld (Runtime class dictionary)
- ArenaInfo.ArenaInfo - **DECLARES_METHOD** -> ArenaInfo.ArenaInfo.onEnterWorld (Runtime class dictionary)
- ArenaInfo.ArenaInfo - **DECLARES_METHOD** -> ArenaInfo.ArenaInfo.showCarpetBombing (Runtime class dictionary)
- ArenaInfo - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- ArenaInfo.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaInfo.IBattleSessionProvider.dynamic (Runtime property descriptor)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaInfo.IBattleSessionProvider.battleCache (Runtime property descriptor)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaInfo.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.start (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.exit (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaInfo.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.stop (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaInfo.IBattleSessionProvider.shared (Runtime property descriptor)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaInfo.IBattleSessionProvider.invitations (Runtime property descriptor)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.getCtx (Runtime class dictionary)
- ArenaInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaInfo.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- ArenaInfo.BWEntitiyComponentTracker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaInfo.BWEntitiyComponentTracker - **DECLARES_METHOD** -> ArenaInfo.BWEntitiyComponentTracker.onDynamicComponentDestroyed (Runtime class dictionary)
- ArenaInfo.BWEntitiyComponentTracker - **DECLARES_METHOD** -> ArenaInfo.BWEntitiyComponentTracker.onDynamicComponentCreated (Runtime class dictionary)
- ArenaInfo - **IMPORTS** -> BigWorld (Runtime module namespace reference)