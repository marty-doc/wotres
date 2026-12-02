# AtGunpoint

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/AtGunpoint
- **Objects:** 44
- **Updated:** 2026-12-02 10:56:36

## Objects

### AtGunpoint

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AtGunpoint.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ARTY_HIT_PREDICTION_EPSILON_YAW", 
    "AtGunpoint", 
    "BigWorld", 
    "IBattleSessionProvider", 
    "absolute_import", 
    "almostZero", 
    "dependency"
  ]
}

### AtGunpoint.ARTY_HIT_PREDICTION_EPSILON_YAW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1e-05

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### AtGunpoint.AtGunpoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_AtGunpoint__guiSessionProvider", 
    "_AtGunpoint__isSameYaw", 
    "_avatar", 
    "onDestroy", 
    "setSlice_attackers"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### AtGunpoint.AtGunpoint._AtGunpoint__isSameYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.AtGunpoint"
}

### AtGunpoint.AtGunpoint._avatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.AtGunpoint"
}

**Additional Topics:** Entities and Components

### AtGunpoint.AtGunpoint.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.AtGunpoint"
}

**Additional Topics:** Damage and Destruction

### AtGunpoint.AtGunpoint.setSlice_attackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.AtGunpoint"
}

### AtGunpoint.IBattleSessionProvider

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

### AtGunpoint.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### AtGunpoint.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction

### AtGunpoint.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### AtGunpoint.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### AtGunpoint.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### AtGunpoint.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### AtGunpoint.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### AtGunpoint.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### AtGunpoint.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### AtGunpoint.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### AtGunpoint.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### AtGunpoint.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Social Features and Communication

### AtGunpoint.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Security and Validation, Vehicles

### AtGunpoint.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### AtGunpoint.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### AtGunpoint.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### AtGunpoint.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### AtGunpoint.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### AtGunpoint.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### AtGunpoint.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### AtGunpoint.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### AtGunpoint.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives

### AtGunpoint.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### AtGunpoint.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Vehicles

### AtGunpoint.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### AtGunpoint.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### AtGunpoint.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### AtGunpoint.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### AtGunpoint.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### AtGunpoint.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### AtGunpoint.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### AtGunpoint.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components

### AtGunpoint.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### AtGunpoint.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### AtGunpoint.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AtGunpoint.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Vehicles

### AtGunpoint.almostZero

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- AtGunpoint.AtGunpoint - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- AtGunpoint.AtGunpoint - **DECLARES_METHOD** -> AtGunpoint.AtGunpoint._avatar (Runtime class dictionary)
- AtGunpoint.AtGunpoint - **DECLARES_METHOD** -> AtGunpoint.AtGunpoint.setSlice_attackers (Runtime class dictionary)
- AtGunpoint.AtGunpoint - **DECLARES_METHOD** -> AtGunpoint.AtGunpoint._AtGunpoint__isSameYaw (Runtime class dictionary)
- AtGunpoint.AtGunpoint - **DECLARES_METHOD** -> AtGunpoint.AtGunpoint.onDestroy (Runtime class dictionary)
- AtGunpoint - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AtGunpoint.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_PROPERTY** -> AtGunpoint.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_PROPERTY** -> AtGunpoint.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_PROPERTY** -> AtGunpoint.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.start (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.exit (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_PROPERTY** -> AtGunpoint.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.stop (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_PROPERTY** -> AtGunpoint.IBattleSessionProvider.shared (Runtime property descriptor)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_PROPERTY** -> AtGunpoint.IBattleSessionProvider.invitations (Runtime property descriptor)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AtGunpoint.IBattleSessionProvider - **DECLARES_METHOD** -> AtGunpoint.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AtGunpoint - **IMPORTS** -> BigWorld (Runtime module namespace reference)