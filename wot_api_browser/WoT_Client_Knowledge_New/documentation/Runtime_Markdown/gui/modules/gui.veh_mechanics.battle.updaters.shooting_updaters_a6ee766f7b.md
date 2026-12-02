# gui.veh_mechanics.battle.updaters.shooting_updaters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.veh_mechanics.battle.updaters.shooting_updaters
- **Objects:** 53
- **Updated:** 2026-12-02 11:17:43

## Objects

### gui.veh_mechanics.battle.updaters.shooting_updaters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/veh_mechanics/battle/updaters/shooting_updaters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "IBattleSessionProvider", 
    "IShootingReactionsView", 
    "ShootingReactionsUpdater", 
    "VehiclePassengerInfoWatcher", 
    "ViewUpdater", 
    "absolute_import", 
    "dependency", 
    "hasVehiclePassengerCtrl", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### gui.veh_mechanics.battle.updaters.shooting_updaters.IShootingReactionsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "onDiscreteShotsDone"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.IShootingReactionsView.onDiscreteShotsDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationSlot, isCurrentVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IShootingReactionsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ShootingReactionsUpdater__onDiscreteShotsDone", 
    "_ShootingReactionsUpdater__sessionProvider", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater", 
    "gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater._ShootingReactionsUpdater__onDiscreteShotsDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getVehiclePassengerCtrl", 
    "getVehiclePassengerCurrentVehicleID", 
    "startVehiclePassengerLateListening", 
    "startVehiclePassengerListening", 
    "stopVehiclePassengerListening"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.startVehiclePassengerListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.stopVehiclePassengerListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "view"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater.view

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.shooting_updaters.hasVehiclePassengerCtrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctrlName=passengerCtrl, defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

## Relationships

- gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater.destroy (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater - **DECLARES_PROPERTY** -> gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater.view (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.shooting_updaters - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher - **INHERITS** -> gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.stopVehiclePassengerListening (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.startVehiclePassengerListening (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IShootingReactionsView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IShootingReactionsView - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IShootingReactionsView.onDiscreteShotsDone (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.start (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater - **INHERITS** -> gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater._ShootingReactionsUpdater__onDiscreteShotsDone (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater.finalize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater.initialize (Runtime class dictionary)