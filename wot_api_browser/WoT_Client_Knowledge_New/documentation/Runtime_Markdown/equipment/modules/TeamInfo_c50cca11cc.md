# TeamInfo

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/TeamInfo
- **Objects:** 44
- **Updated:** 2026-12-02 10:57:07

## Objects

### TeamInfo

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/TeamInfo.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "IBattleSessionProvider", 
    "LOG_DEBUG_DEV", 
    "TeamInfo", 
    "absolute_import", 
    "dependency"
  ]
}

### TeamInfo.IBattleSessionProvider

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

**Additional Topics:** Battle Logic

### TeamInfo.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### TeamInfo.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction

### TeamInfo.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### TeamInfo.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### TeamInfo.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### TeamInfo.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### TeamInfo.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### TeamInfo.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### TeamInfo.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### TeamInfo.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### TeamInfo.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### TeamInfo.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Social Features and Communication

### TeamInfo.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Security and Validation, Vehicles

### TeamInfo.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### TeamInfo.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### TeamInfo.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### TeamInfo.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### TeamInfo.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### TeamInfo.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### TeamInfo.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### TeamInfo.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### TeamInfo.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives

### TeamInfo.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### TeamInfo.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Vehicles

### TeamInfo.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### TeamInfo.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### TeamInfo.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### TeamInfo.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### TeamInfo.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### TeamInfo.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### TeamInfo.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### TeamInfo.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components

### TeamInfo.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### TeamInfo.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### TeamInfo.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Vehicles

### TeamInfo.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### TeamInfo.TeamInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_TeamInfo__sessionProvider", 
    "onCombatEquipmentUsed", 
    "onDynamicComponentCreated", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "showHittingArea"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### TeamInfo.TeamInfo.onCombatEquipmentUsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, equipmentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.TeamInfo"
}

**Additional Topics:** Battle Logic

### TeamInfo.TeamInfo.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.TeamInfo"
}

**Additional Topics:** Entities and Components, User Interface

### TeamInfo.TeamInfo.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.TeamInfo"
}

### TeamInfo.TeamInfo.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.TeamInfo"
}

### TeamInfo.TeamInfo.showHittingArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentID, hittingPoint, hittingDirection, hittingTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfo.TeamInfo"
}

## Relationships

- TeamInfo - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- TeamInfo.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfo.IBattleSessionProvider.dynamic (Runtime property descriptor)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfo.IBattleSessionProvider.battleCache (Runtime property descriptor)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfo.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.start (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.exit (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfo.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.stop (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfo.IBattleSessionProvider.shared (Runtime property descriptor)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfo.IBattleSessionProvider.invitations (Runtime property descriptor)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.getCtx (Runtime class dictionary)
- TeamInfo.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfo.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- TeamInfo.TeamInfo - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- TeamInfo.TeamInfo - **DECLARES_METHOD** -> TeamInfo.TeamInfo.onLeaveWorld (Runtime class dictionary)
- TeamInfo.TeamInfo - **DECLARES_METHOD** -> TeamInfo.TeamInfo.onCombatEquipmentUsed (Runtime class dictionary)
- TeamInfo.TeamInfo - **DECLARES_METHOD** -> TeamInfo.TeamInfo.onEnterWorld (Runtime class dictionary)
- TeamInfo.TeamInfo - **DECLARES_METHOD** -> TeamInfo.TeamInfo.onDynamicComponentCreated (Runtime class dictionary)
- TeamInfo.TeamInfo - **DECLARES_METHOD** -> TeamInfo.TeamInfo.showHittingArea (Runtime class dictionary)
- TeamInfo - **IMPORTS** -> BigWorld (Runtime module namespace reference)