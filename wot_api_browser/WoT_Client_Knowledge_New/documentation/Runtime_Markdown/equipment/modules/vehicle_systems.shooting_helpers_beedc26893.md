# vehicle_systems.shooting_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicle_systems.shooting_helpers
- **Objects:** 45
- **Updated:** 2026-12-02 11:23:22

## Objects

### vehicle_systems.shooting_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/shooting_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BigWorld", 
    "DEFAULT_GUN_INDEX", 
    "IBattleSessionProvider", 
    "IS_CLIENT", 
    "absolute_import", 
    "dependency", 
    "gun_events", 
    "invokeShotsDoneStatus", 
    "notifyArenaVehicleShot", 
    "notifyVehicleDiscreteShots", 
    "processVehicleDiscreteShots", 
    "processVehicleMultiShot", 
    "processVehicleSingleShot", 
    "typing"
  ]
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.DEFAULT_GUN_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Platform and System Integration

### vehicle_systems.shooting_helpers.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Social Features and Communication, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Platform and System Integration, Social Features and Communication

### vehicle_systems.shooting_helpers.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Security and Validation, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Replays and Battle Recording, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Platform and System Integration

### vehicle_systems.shooting_helpers.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Platform and System Integration

### vehicle_systems.shooting_helpers.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Platform and System Integration

### vehicle_systems.shooting_helpers.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives, Platform and System Integration

### vehicle_systems.shooting_helpers.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.shooting_helpers.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.invokeShotsDoneStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.notifyArenaVehicleShot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Events and Handlers, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.notifyVehicleDiscreteShots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.processVehicleDiscreteShots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, gunInstallationSlot)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.processVehicleMultiShot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, gunInstallationSlot, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.shooting_helpers.processVehicleSingleShot

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicles

## Relationships

- vehicle_systems.shooting_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- vehicle_systems.shooting_helpers - **IMPORTS** -> cgf_events.gun_events (Runtime module namespace reference)
- vehicle_systems.shooting_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.dynamic (Runtime property descriptor)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.battleCache (Runtime property descriptor)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.start (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.exit (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.stop (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.shared (Runtime property descriptor)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.invitations (Runtime property descriptor)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.getCtx (Runtime class dictionary)
- vehicle_systems.shooting_helpers.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.shooting_helpers.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- vehicle_systems.shooting_helpers - **IMPORTS** -> BigWorld (Runtime module namespace reference)