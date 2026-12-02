# vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations
- **Objects:** 54
- **Updated:** 2026-12-02 11:23:25

## Objects

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/auxiliary_rocket_launcher/custom_integrations.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ArmorFlashlightHideReason", 
    "AuxiliaryRocketLauncherCustomIntegrations", 
    "ContainersListener", 
    "IBattleSessionProvider", 
    "IMechanicStatesListenerLogic", 
    "absolute_import", 
    "dependency", 
    "eventHandler", 
    "ifPlayerVehicle", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ArmorFlashlightHideReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "HE_ROCKET_AIMING_MODE", 
    "USER_HIDDEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Armor and Protection, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_AuxiliaryRocketLauncherCustomIntegrations__sessionProvider", 
    "_AuxiliaryRocketLauncherCustomIntegrations__updateArmorFlashlightVisibility", 
    "isPlayerVehicle", 
    "onEventsContainerDestroy", 
    "onStatePrepared", 
    "onStateTransition"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations._AuxiliaryRocketLauncherCustomIntegrations__updateArmorFlashlightVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations"
}

**Additional Topics:** Armor and Protection, Detection and Visibility, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.onEventsContainerDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener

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

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Social Features and Communication, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Security and Validation, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic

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

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic"
}

**Additional Topics:** Detection and Visibility, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStateTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Timers and Scheduling, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ifPlayerVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ArmorFlashlightHideReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations - **IMPORTS** -> weakref (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener - **INHERITS** -> events_handler.EventsHandler (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener.subscribeTo (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.dynamic (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.battleCache (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.start (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.exit (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.stop (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.shared (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.invitations (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.getCtx (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.onEventsContainerDestroy (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.isPlayerVehicle (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations._AuxiliaryRocketLauncherCustomIntegrations__updateArmorFlashlightVisibility (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.onStatePrepared (Runtime class dictionary)