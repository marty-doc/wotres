# vehicle_systems.components.engine_state

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/vehicle_systems.components.engine_state
- **Objects:** 63
- **Updated:** 2026-12-02 11:23:20

## Objects

### vehicle_systems.components.engine_state

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/components/engine_state.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "EngineLoad", 
    "EngineState", 
    "GameplayStateID", 
    "IBattleSessionProvider", 
    "IGameplayLogic", 
    "_ENGINE_START_STATE_IDS", 
    "_StateConvertor", 
    "_delayEngineStart", 
    "_getTimeToBattleStart", 
    "absolute_import", 
    "checkEngineStart", 
    "dependency", 
    "getEngineStateFromName", 
    "notifyEngineOnArenaPeriodChange", 
    "uniform"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.engine_state.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.EngineLoad

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_HIGH", 
    "_IDLE", 
    "_MEDIUM", 
    "_STOPPED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.engine_state.EngineState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CRITICAL", 
    "DESTROYED", 
    "NORMAL", 
    "REPAIRED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.engine_state.GameplayStateID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "ACCOUNT", 
    "ACCOUNT_ENTERING", 
    "ACCOUNT_EXITING", 
    "ACCOUNT_SHOW_GUI", 
    "AVATAR", 
    "AVATAR_ARENA_INFO", 
    "AVATAR_ARENA_LOADED", 
    "AVATAR_ENTERING", 
    "AVATAR_EXITING", 
    "AVATAR_SHOW_GUI", 
    "BATTLE", 
    "BATTLE_REPLAY", 
    "BATTLE_REPLAY_FINISHED", 
    "BATTLE_REPLAY_LOADING", 
    "BATTLE_REPLAY_NEXT", 
    "BATTLE_REPLAY_PLAYING", 
    "BATTLE_REPLAY_REWIND", 
    "BATTLE_REPLAY_STARTING", 
    "BATTLE_REPLAY_VERSION_DIFFERS", 
    "LOGIN", 
    "OFFLINE", 
    "ONLINE", 
    "PREBATTLE", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_LOADING", 
    "SERVER_REPLAY_ENTERING", 
    "SERVER_REPLAY_EXITING", 
    "SYNCHRONIZATION", 
    "WAITING_MAIN_LOOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.engine_state.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### vehicle_systems.components.engine_state.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### vehicle_systems.components.engine_state.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### vehicle_systems.components.engine_state.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### vehicle_systems.components.engine_state.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### vehicle_systems.components.engine_state.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### vehicle_systems.components.engine_state.IGameplayLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.engine_state.IGameplayLogic.addOneshotObserver

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### vehicle_systems.components.engine_state.IGameplayLogic.addStateEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.engine_state.IGameplayLogic.addStateExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.engine_state.IGameplayLogic.addStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### vehicle_systems.components.engine_state.IGameplayLogic.goToLoginByDisconnectRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.engine_state.IGameplayLogic.goToLoginByError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.engine_state.IGameplayLogic.goToLoginByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IGameplayLogic.goToLoginByKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.engine_state.IGameplayLogic.goToLoginByRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.engine_state.IGameplayLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.IGameplayLogic.quitFromGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.engine_state.IGameplayLogic.removeStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### vehicle_systems.components.engine_state.IGameplayLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.engine_state.IGameplayLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.engine_state.IGameplayLogic.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.engine_state._delayEngineStart

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Timers and Scheduling

### vehicle_systems.components.engine_state._getTimeToBattleStart

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arena)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.engine_state.checkEngineStart

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (detailedEngineState, period)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.engine_state.getEngineStateFromName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (stateName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.engine_state.notifyEngineOnArenaPeriodChange

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (detailedEngineState, period)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### vehicle_systems.components.engine_state.uniform

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self, a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

## Relationships

- vehicle_systems.components.engine_state.GameplayStateID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.engine_state.EngineState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.engine_state - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- vehicle_systems.components.engine_state.EngineLoad - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicle_systems.components.engine_state.IBattleSessionProvider.dynamic (Runtime property descriptor)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicle_systems.components.engine_state.IBattleSessionProvider.battleCache (Runtime property descriptor)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicle_systems.components.engine_state.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.start (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.exit (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicle_systems.components.engine_state.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.stop (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicle_systems.components.engine_state.IBattleSessionProvider.shared (Runtime property descriptor)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicle_systems.components.engine_state.IBattleSessionProvider.invitations (Runtime property descriptor)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.getCtx (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- vehicle_systems.components.engine_state - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- vehicle_systems.components.engine_state.IGameplayLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.engine_state.IGameplayLogic - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IGameplayLogic.quitFromGame (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IGameplayLogic.stop (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IGameplayLogic.tick (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IGameplayLogic.postStateEvent (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IGameplayLogic.start (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic - **DECLARES_METHOD** -> vehicle_systems.components.engine_state.IGameplayLogic.addStateObserver (Runtime class dictionary)