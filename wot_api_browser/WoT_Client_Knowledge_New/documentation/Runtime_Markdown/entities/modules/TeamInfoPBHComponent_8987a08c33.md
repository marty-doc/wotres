# TeamInfoPBHComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/TeamInfoPBHComponent
- **Objects:** 54
- **Updated:** 2026-12-02 10:57:07

## Objects

### TeamInfoPBHComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/TeamInfoPBHComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "TeamInfoPBHComponent", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "isPlayerAvatar", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoPBHComponent.DynamicScriptComponent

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

### TeamInfoPBHComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoPBHComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoPBHComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoPBHComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoPBHComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoPBHComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoPBHComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.IBattleSessionProvider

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

### TeamInfoPBHComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### TeamInfoPBHComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### TeamInfoPBHComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### TeamInfoPBHComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### TeamInfoPBHComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### TeamInfoPBHComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### TeamInfoPBHComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### TeamInfoPBHComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### TeamInfoPBHComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### TeamInfoPBHComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### TeamInfoPBHComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### TeamInfoPBHComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### TeamInfoPBHComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### TeamInfoPBHComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### TeamInfoPBHComponent.TeamInfoPBHComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_TeamInfoPBHComponent__convertWinnerToDict", 
    "_TeamInfoPBHComponent__sessionProvider", 
    "_TeamInfoPBHComponent__updateWinnersInfo", 
    "_onAvatarReady", 
    "getInstance", 
    "set_winners"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoPBHComponent.TeamInfoPBHComponent._TeamInfoPBHComponent__convertWinnerToDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, winner)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.TeamInfoPBHComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoPBHComponent.TeamInfoPBHComponent._TeamInfoPBHComponent__updateWinnersInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.TeamInfoPBHComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoPBHComponent.TeamInfoPBHComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.TeamInfoPBHComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoPBHComponent.TeamInfoPBHComponent.getInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.TeamInfoPBHComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoPBHComponent.TeamInfoPBHComponent.set_winners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoPBHComponent.TeamInfoPBHComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TeamInfoPBHComponent._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### TeamInfoPBHComponent.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- TeamInfoPBHComponent.TeamInfoPBHComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- TeamInfoPBHComponent.TeamInfoPBHComponent - **DECLARES_METHOD** -> TeamInfoPBHComponent.TeamInfoPBHComponent.getInstance (Runtime class dictionary)
- TeamInfoPBHComponent.TeamInfoPBHComponent - **DECLARES_METHOD** -> TeamInfoPBHComponent.TeamInfoPBHComponent._onAvatarReady (Runtime class dictionary)
- TeamInfoPBHComponent.TeamInfoPBHComponent - **DECLARES_METHOD** -> TeamInfoPBHComponent.TeamInfoPBHComponent._TeamInfoPBHComponent__updateWinnersInfo (Runtime class dictionary)
- TeamInfoPBHComponent.TeamInfoPBHComponent - **DECLARES_METHOD** -> TeamInfoPBHComponent.TeamInfoPBHComponent.set_winners (Runtime class dictionary)
- TeamInfoPBHComponent.TeamInfoPBHComponent - **DECLARES_METHOD** -> TeamInfoPBHComponent.TeamInfoPBHComponent._TeamInfoPBHComponent__convertWinnerToDict (Runtime class dictionary)
- TeamInfoPBHComponent - **IMPORTS** -> logging (Runtime module namespace reference)
- TeamInfoPBHComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- TeamInfoPBHComponent.DynamicScriptComponent - **DECLARES_METHOD** -> TeamInfoPBHComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- TeamInfoPBHComponent.DynamicScriptComponent - **DECLARES_METHOD** -> TeamInfoPBHComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- TeamInfoPBHComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> TeamInfoPBHComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- TeamInfoPBHComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> TeamInfoPBHComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- TeamInfoPBHComponent.DynamicScriptComponent - **DECLARES_METHOD** -> TeamInfoPBHComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- TeamInfoPBHComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> TeamInfoPBHComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- TeamInfoPBHComponent.DynamicScriptComponent - **DECLARES_METHOD** -> TeamInfoPBHComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- TeamInfoPBHComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> TeamInfoPBHComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- TeamInfoPBHComponent - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- TeamInfoPBHComponent - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- TeamInfoPBHComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- TeamInfoPBHComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfoPBHComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfoPBHComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfoPBHComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.start (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfoPBHComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfoPBHComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfoPBHComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoPBHComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- TeamInfoPBHComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)