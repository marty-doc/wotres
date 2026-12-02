# avatar_components.vehicle_health_broadcast_listener_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Damage and Destruction
- **Identifier:** REPL://module/avatar_components.vehicle_health_broadcast_listener_component
- **Objects:** 44
- **Updated:** 2026-12-02 10:57:28

## Objects

### avatar_components.vehicle_health_broadcast_listener_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/avatar_components/vehicle_health_broadcast_listener_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IBattleSessionProvider", 
    "VehicleHealthBroadcastListenerComponent", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider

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

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Client-Server Communication, Equipment and Consumables

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Events and Handlers

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Visual Effects, Equipment and Consumables

### avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Ballistics and Shells, Battle Logic, Equipment and Consumables

### avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "guiSessionProvider", 
    "handleKey", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onVehicleHealthChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.onBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.onBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.onVehicleHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newHealth, attackerID, attackReasonID, attackReasonExtID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- avatar_components.vehicle_health_broadcast_listener_component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.start (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.exit (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.stop (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.shared (Runtime property descriptor)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.invitations (Runtime property descriptor)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.onVehicleHealthChanged (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.onEnterWorld (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.onBecomeNonPlayer (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.onLeaveWorld (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.onBecomePlayer (Runtime class dictionary)
- avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent - **DECLARES_METHOD** -> avatar_components.vehicle_health_broadcast_listener_component.VehicleHealthBroadcastListenerComponent.handleKey (Runtime class dictionary)