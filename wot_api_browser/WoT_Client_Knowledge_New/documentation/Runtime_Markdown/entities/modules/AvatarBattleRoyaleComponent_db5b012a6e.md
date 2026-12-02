# AvatarBattleRoyaleComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AvatarBattleRoyaleComponent
- **Objects:** 48
- **Updated:** 2026-12-02 10:56:37

## Objects

### AvatarBattleRoyaleComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/AvatarBattleRoyaleComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AvatarBattleRoyaleComponent", 
    "BattleReplay", 
    "BigWorld", 
    "EventsSubscriber", 
    "IBattleSessionProvider", 
    "absolute_import", 
    "dependency", 
    "g_replayEvents"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_AvatarBattleRoyaleComponent__onTimeWarpFinish", 
    "_AvatarBattleRoyaleComponent__onTimeWarpStart", 
    "onLeaveWorld", 
    "sessionProvider", 
    "set_playerPlace"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "Event.EventsSubscriber"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent._AvatarBattleRoyaleComponent__onTimeWarpFinish

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent._AvatarBattleRoyaleComponent__onTimeWarpStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent.set_playerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.EventsSubscriber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addCallbackOnUnsubscribe", 
    "subscribeToContextEvent", 
    "subscribeToEvent", 
    "unsubscribeFromAllEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.EventsSubscriber.addCallbackOnUnsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.EventsSubscriber"
}

**Additional Topics:** Events and Handlers

### AvatarBattleRoyaleComponent.EventsSubscriber.subscribeToContextEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, delegate, *contextIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.EventsSubscriber"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.EventsSubscriber.subscribeToEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, delegate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.EventsSubscriber"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.EventsSubscriber.unsubscribeFromAllEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.EventsSubscriber"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### AvatarBattleRoyaleComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### AvatarBattleRoyaleComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### AvatarBattleRoyaleComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### AvatarBattleRoyaleComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### AvatarBattleRoyaleComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### AvatarBattleRoyaleComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### AvatarBattleRoyaleComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### AvatarBattleRoyaleComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### AvatarBattleRoyaleComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### AvatarBattleRoyaleComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### AvatarBattleRoyaleComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### AvatarBattleRoyaleComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### AvatarBattleRoyaleComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### AvatarBattleRoyaleComponent.g_replayEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_ReplayEvents__isLastWarpRewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onPlaybackSpeedChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isRecording", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpFinish", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPause", 
      "type": "Event.Event"
    }, 
    {
      "name": "onWatcherNotify", 
      "type": "Event.Event"
    }, 
    {
      "name": "onMuteSound", 
      "type": "Event.Event"
    }, 
    {
      "name": "onReplayTerminated", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ReplayEvents__isPlaying", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpStart", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReplayEvents._ReplayEvents"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- AvatarBattleRoyaleComponent - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- AvatarBattleRoyaleComponent.EventsSubscriber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarBattleRoyaleComponent.EventsSubscriber - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.EventsSubscriber.subscribeToContextEvent (Runtime class dictionary)
- AvatarBattleRoyaleComponent.EventsSubscriber - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.EventsSubscriber.subscribeToEvent (Runtime class dictionary)
- AvatarBattleRoyaleComponent.EventsSubscriber - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.EventsSubscriber.addCallbackOnUnsubscribe (Runtime class dictionary)
- AvatarBattleRoyaleComponent.EventsSubscriber - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.EventsSubscriber.unsubscribeFromAllEvents (Runtime class dictionary)
- AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent - **INHERITS** -> Event.EventsSubscriber (Runtime class __bases__)
- AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent.onLeaveWorld (Runtime class dictionary)
- AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent._AvatarBattleRoyaleComponent__onTimeWarpStart (Runtime class dictionary)
- AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent.set_playerPlace (Runtime class dictionary)
- AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent._AvatarBattleRoyaleComponent__onTimeWarpFinish (Runtime class dictionary)
- AvatarBattleRoyaleComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AvatarBattleRoyaleComponent - **EXPOSES_RUNTIME_INSTANCE** -> ReplayEvents._ReplayEvents (Instance found in module global namespace)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarBattleRoyaleComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarBattleRoyaleComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)