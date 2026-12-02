# vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging
- **Objects:** 58
- **Updated:** 2026-12-02 11:23:26

## Objects

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/low_charge_shot/private/mechanic_logging.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CANT_SHOOT_ERROR", 
    "ContainersListener", 
    "IBattleSessionProvider", 
    "IMechanicStatesListenerLogic", 
    "LowChargeShotReloadingState", 
    "LowChargeShotUILogger", 
    "LowChargeShotUILogging", 
    "absolute_import", 
    "dependency", 
    "eventHandler"
  ]
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.CANT_SHOOT_ERROR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CHARGE_SHOT_BLOCKING", 
    "EMPTY_AUTO_CLIP", 
    "EMPTY_CLIP", 
    "GUN_OVERHEATED", 
    "LOW_CHARGE_SHOT_BLOCKING", 
    "NO_AMMO", 
    "RELOADING", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.ContainersListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo"
  ], 
  "bases": [
    "events_handler.EventsHandler", 
    "events_containers.common.containers.interfaces.IClientEventsContainerListener"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.ContainersListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.ContainersListener"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.ContainersListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.ContainersListener"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Logging and Diagnostics

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Social Features and Communication, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Logging and Diagnostics, Social Features and Communication

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Security and Validation, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Replays and Battle Recording, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Logging and Diagnostics

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Logging and Diagnostics

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Logging and Diagnostics

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Logging and Diagnostics, Missions and Objectives

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick", 
    "onStateTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic.onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic"
}

**Additional Topics:** Detection and Visibility, Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic.onStateTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Timers and Scheduling, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotReloadingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALMOST_FINISHED", 
    "EMPTY", 
    "FULL_CHARGE", 
    "INITIAL_RELOAD", 
    "LOW_CHARGE", 
    "NONE", 
    "QUICK_RELOAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "onAlmostFinishedClicked", 
    "onAlmostFinishedEnded", 
    "onAlmostFinishedStarted"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger.onAlmostFinishedClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger"
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger.onAlmostFinishedEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger"
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger.onAlmostFinishedStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger"
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_LowChargeShotUILogging__onShotBlocked", 
    "_LowChargeShotUILogging__sessionProvider", 
    "onEventsContainerDestroy", 
    "onStatePrepared", 
    "onStateTransition", 
    "subscribe"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging._LowChargeShotUILogging__onShotBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, error)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging"
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging.onEventsContainerDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging"
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging"
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicComponent, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotReloadingState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.CANT_SHOOT_ERROR - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.ContainersListener - **INHERITS** -> events_handler.EventsHandler (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.ContainersListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.ContainersListener - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.ContainersListener.subscribeTo (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.ContainersListener - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging.onEventsContainerDestroy (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging.subscribe (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging._LowChargeShotUILogging__onShotBlocked (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogging.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.dynamic (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.battleCache (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.start (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.exit (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.stop (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.shared (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.invitations (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.getCtx (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger.onAlmostFinishedEnded (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger.onAlmostFinishedStarted (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging.LowChargeShotUILogger.onAlmostFinishedClicked (Runtime class dictionary)