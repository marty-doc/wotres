# gui.battle_control.controllers.vehicles_tracking.tracking_mixins

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.vehicles_tracking.tracking_mixins
- **Objects:** 47
- **Updated:** 2026-12-02 11:04:17

## Objects

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_mixins.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "IBattleSessionProvider", 
    "IVehiclesTrackingWatcher", 
    "TYPE_CHECKING", 
    "VehiclesTrackingWatcher", 
    "absolute_import", 
    "dependency", 
    "hasVehiclesTrackingCtrl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IVehiclesTrackingWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getVehiclesTrackingCtrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IVehiclesTrackingWatcher.getVehiclesTrackingCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IVehiclesTrackingWatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getVehiclesTrackingCtrl", 
    "startCurrentVehicleMechanicsTracking", 
    "startVehicleMechanicsTracking", 
    "stopCurrentVehicleMechanicsTracking", 
    "stopVehicleMechanicsTracking"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher.getVehiclesTrackingCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher.startCurrentVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher.startVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher.stopCurrentVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher.stopVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.vehicles_tracking.tracking_mixins.hasVehiclesTrackingCtrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctrlName=vehiclesTrackingCtrl, defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

## Relationships

- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher - **INHERITS** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher.getVehiclesTrackingCtrl (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher.startCurrentVehicleMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher.stopVehicleMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher.startVehicleMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher.stopCurrentVehicleMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IVehiclesTrackingWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IVehiclesTrackingWatcher - **DECLARES_METHOD** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.IVehiclesTrackingWatcher.getVehiclesTrackingCtrl (Runtime class dictionary)