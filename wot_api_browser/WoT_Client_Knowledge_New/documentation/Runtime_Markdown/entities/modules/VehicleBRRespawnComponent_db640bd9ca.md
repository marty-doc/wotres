# VehicleBRRespawnComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/VehicleBRRespawnComponent
- **Objects:** 59
- **Updated:** 2026-12-02 10:57:09

## Objects

### VehicleBRRespawnComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/VehicleBRRespawnComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "VehicleBRRespawnComponent", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.DynamicScriptComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider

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

### VehicleBRRespawnComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### VehicleBRRespawnComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### VehicleBRRespawnComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### VehicleBRRespawnComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### VehicleBRRespawnComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### VehicleBRRespawnComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### VehicleBRRespawnComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### VehicleBRRespawnComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### VehicleBRRespawnComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### VehicleBRRespawnComponent.VehicleBRRespawnComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_VehicleBRRespawnComponent__updateLives", 
    "_VehicleBRRespawnComponent__updateResurrectTime", 
    "_VehicleBRRespawnComponent__updateTeammateResurrectTime", 
    "_VehicleBRRespawnComponent__updateTimeBlockToResurrect", 
    "_onAvatarReady", 
    "checkCurrentVehicle", 
    "componentChanged", 
    "sessionProvider", 
    "set_lives", 
    "set_resurrectTime", 
    "set_teammateResurrectTime", 
    "set_timeBlockToResurrect"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.VehicleBRRespawnComponent._VehicleBRRespawnComponent__updateLives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lives, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.VehicleBRRespawnComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.VehicleBRRespawnComponent._VehicleBRRespawnComponent__updateResurrectTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resurrectTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.VehicleBRRespawnComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.VehicleBRRespawnComponent._VehicleBRRespawnComponent__updateTeammateResurrectTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teammateResurrectTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.VehicleBRRespawnComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.VehicleBRRespawnComponent._VehicleBRRespawnComponent__updateTimeBlockToResurrect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.VehicleBRRespawnComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.VehicleBRRespawnComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.VehicleBRRespawnComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.VehicleBRRespawnComponent.checkCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.VehicleBRRespawnComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.VehicleBRRespawnComponent.componentChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.VehicleBRRespawnComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.VehicleBRRespawnComponent.set_lives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.VehicleBRRespawnComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.VehicleBRRespawnComponent.set_resurrectTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.VehicleBRRespawnComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.VehicleBRRespawnComponent.set_teammateResurrectTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.VehicleBRRespawnComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent.VehicleBRRespawnComponent.set_timeBlockToResurrect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBRRespawnComponent.VehicleBRRespawnComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleBRRespawnComponent._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Vehicles

## Relationships

- VehicleBRRespawnComponent - **IMPORTS** -> logging (Runtime module namespace reference)
- VehicleBRRespawnComponent - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- VehicleBRRespawnComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleBRRespawnComponent.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleBRRespawnComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- VehicleBRRespawnComponent.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleBRRespawnComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- VehicleBRRespawnComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleBRRespawnComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- VehicleBRRespawnComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleBRRespawnComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- VehicleBRRespawnComponent.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleBRRespawnComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- VehicleBRRespawnComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleBRRespawnComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- VehicleBRRespawnComponent.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleBRRespawnComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- VehicleBRRespawnComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleBRRespawnComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- VehicleBRRespawnComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- VehicleBRRespawnComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleBRRespawnComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleBRRespawnComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleBRRespawnComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.start (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleBRRespawnComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleBRRespawnComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> VehicleBRRespawnComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- VehicleBRRespawnComponent.IBattleSessionProvider - **DECLARES_METHOD** -> VehicleBRRespawnComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent - **DECLARES_METHOD** -> VehicleBRRespawnComponent.VehicleBRRespawnComponent._onAvatarReady (Runtime class dictionary)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent - **DECLARES_METHOD** -> VehicleBRRespawnComponent.VehicleBRRespawnComponent._VehicleBRRespawnComponent__updateResurrectTime (Runtime class dictionary)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent - **DECLARES_METHOD** -> VehicleBRRespawnComponent.VehicleBRRespawnComponent.set_teammateResurrectTime (Runtime class dictionary)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent - **DECLARES_METHOD** -> VehicleBRRespawnComponent.VehicleBRRespawnComponent.componentChanged (Runtime class dictionary)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent - **DECLARES_METHOD** -> VehicleBRRespawnComponent.VehicleBRRespawnComponent._VehicleBRRespawnComponent__updateTeammateResurrectTime (Runtime class dictionary)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent - **DECLARES_METHOD** -> VehicleBRRespawnComponent.VehicleBRRespawnComponent.set_timeBlockToResurrect (Runtime class dictionary)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent - **DECLARES_METHOD** -> VehicleBRRespawnComponent.VehicleBRRespawnComponent._VehicleBRRespawnComponent__updateLives (Runtime class dictionary)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent - **DECLARES_METHOD** -> VehicleBRRespawnComponent.VehicleBRRespawnComponent.set_resurrectTime (Runtime class dictionary)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent - **DECLARES_METHOD** -> VehicleBRRespawnComponent.VehicleBRRespawnComponent.set_lives (Runtime class dictionary)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent - **DECLARES_METHOD** -> VehicleBRRespawnComponent.VehicleBRRespawnComponent.checkCurrentVehicle (Runtime class dictionary)
- VehicleBRRespawnComponent.VehicleBRRespawnComponent - **DECLARES_METHOD** -> VehicleBRRespawnComponent.VehicleBRRespawnComponent._VehicleBRRespawnComponent__updateTimeBlockToResurrect (Runtime class dictionary)
- VehicleBRRespawnComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)