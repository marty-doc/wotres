# Placement

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Placement
- **Objects:** 55
- **Updated:** 2026-12-02 10:57:01

## Objects

### Placement

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/Placement.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AirDropEvent", 
    "AirdropType", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "IBattleSessionProvider", 
    "IPlacementHandler", 
    "LOG_DEBUG_DEV", 
    "LOG_ERROR", 
    "Placement", 
    "_AirDropCmpHandler", 
    "_AirdropBotHandler", 
    "_AirdropLootHandler", 
    "_TYPE_TO_PLACEMENT", 
    "absolute_import", 
    "dependency", 
    "g_eventBus"
  ]
}

### Placement.AirDropEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AIR_DROP_ENTERED", 
    "AIR_DROP_LANDED", 
    "AIR_DROP_LEFT", 
    "AIR_DROP_NXT_SPAWNED", 
    "AIR_DROP_SPAWNED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Events and Handlers

### Placement.AirdropType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BOT", 
    "BOT_CLING", 
    "LOOT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Placement.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### Placement.IBattleSessionProvider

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

### Placement.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Placement.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction

### Placement.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### Placement.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Placement.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Placement.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Placement.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Placement.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Placement.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Placement.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Placement.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### Placement.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Social Features and Communication

### Placement.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Security and Validation, Vehicles

### Placement.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Placement.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### Placement.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Placement.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### Placement.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### Placement.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Placement.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### Placement.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Placement.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives

### Placement.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Placement.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Vehicles

### Placement.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Placement.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Placement.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Placement.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Placement.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Placement.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Placement.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Placement.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components

### Placement.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Placement.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### Placement.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Vehicles

### Placement.IPlacementHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onCreated", 
    "onDestroyed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### Placement.IPlacementHandler.onCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, placement)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IPlacementHandler"
}

**Additional Topics:** Events and Handlers

### Placement.IPlacementHandler.onDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, placement)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.IPlacementHandler"
}

**Additional Topics:** Damage and Destruction, Events and Handlers

### Placement.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### Placement.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Placement.Placement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### Placement.Placement.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.Placement"
}

### Placement.Placement.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement.Placement"
}

### Placement._AirDropCmpHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_AirDropCmpHandler__CMP_NAME", 
    "_AirDropCmpHandler__guiSessionProvider", 
    "_getAirdropCmp"
  ], 
  "bases": [
    "Placement.IPlacementHandler"
  ]
}

**Additional Topics:** Events and Handlers

### Placement._AirDropCmpHandler._getAirdropCmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement._AirDropCmpHandler"
}

**Additional Topics:** Events and Handlers

### Placement._AirdropBotHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "onCreated"
  ], 
  "bases": [
    "Placement._AirDropCmpHandler"
  ]
}

**Additional Topics:** Events and Handlers

### Placement._AirdropBotHandler.onCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, placement)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement._AirdropBotHandler"
}

**Additional Topics:** Events and Handlers

### Placement._AirdropLootHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onCreated", 
    "onDestroyed"
  ], 
  "bases": [
    "Placement._AirDropCmpHandler"
  ]
}

**Additional Topics:** Events and Handlers

### Placement._AirdropLootHandler.onCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, placement)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement._AirdropLootHandler"
}

**Additional Topics:** Events and Handlers

### Placement._AirdropLootHandler.onDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, placement)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Placement._AirdropLootHandler"
}

**Additional Topics:** Damage and Destruction, Events and Handlers

## Relationships

- Placement.Placement - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- Placement.Placement - **DECLARES_METHOD** -> Placement.Placement.onLeaveWorld (Runtime class dictionary)
- Placement.Placement - **DECLARES_METHOD** -> Placement.Placement.onEnterWorld (Runtime class dictionary)
- Placement.AirDropEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- Placement.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_PROPERTY** -> Placement.IBattleSessionProvider.dynamic (Runtime property descriptor)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_PROPERTY** -> Placement.IBattleSessionProvider.battleCache (Runtime property descriptor)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_PROPERTY** -> Placement.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.start (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.exit (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_PROPERTY** -> Placement.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.stop (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_PROPERTY** -> Placement.IBattleSessionProvider.shared (Runtime property descriptor)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_PROPERTY** -> Placement.IBattleSessionProvider.invitations (Runtime property descriptor)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.getCtx (Runtime class dictionary)
- Placement.IBattleSessionProvider - **DECLARES_METHOD** -> Placement.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- Placement._AirdropBotHandler - **INHERITS** -> Placement._AirDropCmpHandler (Runtime class __bases__)
- Placement._AirdropBotHandler - **DECLARES_METHOD** -> Placement._AirdropBotHandler.onCreated (Runtime class dictionary)
- Placement._AirDropCmpHandler - **INHERITS** -> Placement.IPlacementHandler (Runtime class __bases__)
- Placement._AirDropCmpHandler - **DECLARES_METHOD** -> Placement._AirDropCmpHandler._getAirdropCmp (Runtime class dictionary)
- Placement - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- Placement - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- Placement._AirdropLootHandler - **INHERITS** -> Placement._AirDropCmpHandler (Runtime class __bases__)
- Placement._AirdropLootHandler - **DECLARES_METHOD** -> Placement._AirdropLootHandler.onDestroyed (Runtime class dictionary)
- Placement._AirdropLootHandler - **DECLARES_METHOD** -> Placement._AirdropLootHandler.onCreated (Runtime class dictionary)
- Placement.AirdropType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Placement.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Placement.IPlacementHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Placement.IPlacementHandler - **DECLARES_METHOD** -> Placement.IPlacementHandler.onDestroyed (Runtime class dictionary)
- Placement.IPlacementHandler - **DECLARES_METHOD** -> Placement.IPlacementHandler.onCreated (Runtime class dictionary)