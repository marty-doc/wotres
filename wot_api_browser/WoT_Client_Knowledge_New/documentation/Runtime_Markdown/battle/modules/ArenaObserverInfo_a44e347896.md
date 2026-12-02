# ArenaObserverInfo

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/ArenaObserverInfo
- **Objects:** 42
- **Updated:** 2026-12-02 10:56:36

## Objects

### ArenaObserverInfo

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ArenaObserverInfo.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ArenaObserverInfo", 
    "BigWorld", 
    "IBattleSessionProvider", 
    "LOG_DEBUG_DEV", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.ArenaObserverInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "onDynamicComponentCreated", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "sessionProvider"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.ArenaObserverInfo.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.ArenaObserverInfo"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.ArenaObserverInfo.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.ArenaObserverInfo"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.ArenaObserverInfo.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.ArenaObserverInfo"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.IBattleSessionProvider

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Equipment and Consumables

### ArenaObserverInfo.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Social Features and Communication

### ArenaObserverInfo.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Controls and Input

### ArenaObserverInfo.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Security and Validation

### ArenaObserverInfo.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Replays and Battle Recording

### ArenaObserverInfo.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Equipment and Consumables

### ArenaObserverInfo.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Equipment and Consumables

### ArenaObserverInfo.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Equipment and Consumables

### ArenaObserverInfo.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### ArenaObserverInfo.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### ArenaObserverInfo.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### ArenaObserverInfo.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### ArenaObserverInfo.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### ArenaObserverInfo.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### ArenaObserverInfo.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Visual Effects, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaObserverInfo.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Client-Server Communication, Equipment and Consumables, Events and Handlers

### ArenaObserverInfo.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Logging and Diagnostics

## Relationships

- ArenaObserverInfo - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- ArenaObserverInfo.ArenaObserverInfo - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- ArenaObserverInfo.ArenaObserverInfo - **DECLARES_METHOD** -> ArenaObserverInfo.ArenaObserverInfo.onLeaveWorld (Runtime class dictionary)
- ArenaObserverInfo.ArenaObserverInfo - **DECLARES_METHOD** -> ArenaObserverInfo.ArenaObserverInfo.onDynamicComponentCreated (Runtime class dictionary)
- ArenaObserverInfo.ArenaObserverInfo - **DECLARES_METHOD** -> ArenaObserverInfo.ArenaObserverInfo.onEnterWorld (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaObserverInfo.IBattleSessionProvider.dynamic (Runtime property descriptor)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaObserverInfo.IBattleSessionProvider.battleCache (Runtime property descriptor)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaObserverInfo.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.start (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.exit (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaObserverInfo.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.stop (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaObserverInfo.IBattleSessionProvider.shared (Runtime property descriptor)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_PROPERTY** -> ArenaObserverInfo.IBattleSessionProvider.invitations (Runtime property descriptor)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.getCtx (Runtime class dictionary)
- ArenaObserverInfo.IBattleSessionProvider - **DECLARES_METHOD** -> ArenaObserverInfo.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- ArenaObserverInfo - **IMPORTS** -> BigWorld (Runtime module namespace reference)