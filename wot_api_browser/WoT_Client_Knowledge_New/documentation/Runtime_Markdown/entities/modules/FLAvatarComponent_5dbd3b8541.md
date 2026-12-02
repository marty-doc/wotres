# FLAvatarComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/FLAvatarComponent
- **Objects:** 62
- **Updated:** 2026-12-02 10:56:50

## Objects

### FLAvatarComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/FLAvatarComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BattleReplay", 
    "CallbackDataNames", 
    "DynamicScriptComponent", 
    "FLAvatarComponent", 
    "FLReplayController", 
    "IBattleSessionProvider", 
    "absolute_import", 
    "dependency", 
    "randomReservesEvents"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAvatarComponent.CallbackDataNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "FL_MODIFIER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### FLAvatarComponent.DynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAvatarComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAvatarComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAvatarComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAvatarComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAvatarComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAvatarComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### FLAvatarComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAvatarComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### FLAvatarComponent.FLAvatarComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_FLAvatarComponent__guiSessionProvider", 
    "_onAvatarReady", 
    "callCtrl", 
    "onDestroy", 
    "onTeamLivesRestored", 
    "updatePlayerLives", 
    "updateRespawnCooldowns", 
    "updateRespawnInfo", 
    "updateRespawnVehicles", 
    "updateVehicleLimits"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAvatarComponent.FLAvatarComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.FLAvatarComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAvatarComponent.FLAvatarComponent.callCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.FLAvatarComponent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### FLAvatarComponent.FLAvatarComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.FLAvatarComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### FLAvatarComponent.FLAvatarComponent.onTeamLivesRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.FLAvatarComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### FLAvatarComponent.FLAvatarComponent.updatePlayerLives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lives)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.FLAvatarComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAvatarComponent.FLAvatarComponent.updateRespawnCooldowns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cooldowns)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.FLAvatarComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAvatarComponent.FLAvatarComponent.updateRespawnInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.FLAvatarComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### FLAvatarComponent.FLAvatarComponent.updateRespawnVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.FLAvatarComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### FLAvatarComponent.FLAvatarComponent.updateVehicleLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.FLAvatarComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### FLAvatarComponent.FLReplayController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "delDataCallback", 
    "serializeCallbackData", 
    "setDataCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### FLAvatarComponent.FLReplayController.delDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (eventName, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.FLReplayController"
}

### FLAvatarComponent.FLReplayController.serializeCallbackData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (eventName, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.FLReplayController"
}

### FLAvatarComponent.FLReplayController.setDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (eventName, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.FLReplayController"
}

### FLAvatarComponent.IBattleSessionProvider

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

### FLAvatarComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### FLAvatarComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### FLAvatarComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### FLAvatarComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### FLAvatarComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### FLAvatarComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### FLAvatarComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### FLAvatarComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### FLAvatarComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### FLAvatarComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### FLAvatarComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### FLAvatarComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### FLAvatarComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### FLAvatarComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### FLAvatarComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### FLAvatarComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### FLAvatarComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### FLAvatarComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### FLAvatarComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### FLAvatarComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### FLAvatarComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### FLAvatarComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### FLAvatarComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### FLAvatarComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### FLAvatarComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### FLAvatarComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### FLAvatarComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### FLAvatarComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### FLAvatarComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### FLAvatarComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### FLAvatarComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### FLAvatarComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### FLAvatarComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### FLAvatarComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### FLAvatarComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### FLAvatarComponent.randomReservesEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onUpdate", 
      "type": "Event.Event"
    }, 
    {
      "name": "onSelectedReserve", 
      "type": "Event.Event"
    }, 
    {
      "name": "onChangedReservesModifier", 
      "type": "Event.Event"
    }, 
    {
      "name": "hidePanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShownPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShowPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "showPanel", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReservesEvents.ReservesEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- FLAvatarComponent.FLAvatarComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- FLAvatarComponent.FLAvatarComponent - **DECLARES_METHOD** -> FLAvatarComponent.FLAvatarComponent.updateRespawnInfo (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent - **DECLARES_METHOD** -> FLAvatarComponent.FLAvatarComponent._onAvatarReady (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent - **DECLARES_METHOD** -> FLAvatarComponent.FLAvatarComponent.updateRespawnCooldowns (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent - **DECLARES_METHOD** -> FLAvatarComponent.FLAvatarComponent.updateVehicleLimits (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent - **DECLARES_METHOD** -> FLAvatarComponent.FLAvatarComponent.updateRespawnVehicles (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent - **DECLARES_METHOD** -> FLAvatarComponent.FLAvatarComponent.onDestroy (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent - **DECLARES_METHOD** -> FLAvatarComponent.FLAvatarComponent.updatePlayerLives (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent - **DECLARES_METHOD** -> FLAvatarComponent.FLAvatarComponent.callCtrl (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent - **DECLARES_METHOD** -> FLAvatarComponent.FLAvatarComponent.onTeamLivesRestored (Runtime class dictionary)
- FLAvatarComponent - **EXPOSES_RUNTIME_INSTANCE** -> ReservesEvents.ReservesEvents (Instance found in module global namespace)
- FLAvatarComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- FLAvatarComponent.DynamicScriptComponent - **DECLARES_METHOD** -> FLAvatarComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- FLAvatarComponent.DynamicScriptComponent - **DECLARES_METHOD** -> FLAvatarComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- FLAvatarComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> FLAvatarComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- FLAvatarComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> FLAvatarComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- FLAvatarComponent.DynamicScriptComponent - **DECLARES_METHOD** -> FLAvatarComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- FLAvatarComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> FLAvatarComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- FLAvatarComponent.DynamicScriptComponent - **DECLARES_METHOD** -> FLAvatarComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- FLAvatarComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> FLAvatarComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- FLAvatarComponent - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- FLAvatarComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- FLAvatarComponent.FLReplayController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- FLAvatarComponent.FLReplayController - **DECLARES_METHOD** -> FLAvatarComponent.FLReplayController.setDataCallback (Runtime class dictionary)
- FLAvatarComponent.FLReplayController - **DECLARES_METHOD** -> FLAvatarComponent.FLReplayController.serializeCallbackData (Runtime class dictionary)
- FLAvatarComponent.FLReplayController - **DECLARES_METHOD** -> FLAvatarComponent.FLReplayController.delDataCallback (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> FLAvatarComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> FLAvatarComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> FLAvatarComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.start (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> FLAvatarComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> FLAvatarComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> FLAvatarComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider - **DECLARES_METHOD** -> FLAvatarComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- FLAvatarComponent.CallbackDataNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)