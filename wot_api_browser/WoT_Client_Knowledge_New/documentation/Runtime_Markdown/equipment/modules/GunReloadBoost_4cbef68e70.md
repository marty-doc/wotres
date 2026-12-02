# GunReloadBoost

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/GunReloadBoost
- **Objects:** 46
- **Updated:** 2026-12-02 10:56:54

## Objects

### GunReloadBoost

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/GunReloadBoost.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "GunReloadBoost", 
    "IBattleSessionProvider", 
    "ViewStateComponent", 
    "absolute_import", 
    "cached_property", 
    "dependency"
  ]
}

**Additional Topics:** Turrets and Guns

### GunReloadBoost.GunReloadBoost

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_sessionProvider", 
    "onReloadBoost"
  ], 
  "bases": [
    "view_state_component.ViewStateComponent"
  ]
}

**Additional Topics:** Turrets and Guns

### GunReloadBoost.GunReloadBoost.onReloadBoost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.GunReloadBoost"
}

**Additional Topics:** Turrets and Guns

### GunReloadBoost.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Social Features and Communication, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Security and Validation, Turrets and Guns, Vehicles

### GunReloadBoost.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### GunReloadBoost.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Turrets and Guns, Vehicles

### GunReloadBoost.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### GunReloadBoost.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### GunReloadBoost.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### GunReloadBoost.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Turrets and Guns

### GunReloadBoost.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Turrets and Guns, Vehicles

### GunReloadBoost.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Turrets and Guns, Vehicles

### GunReloadBoost.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Turrets and Guns, Vehicles

### GunReloadBoost.ViewStateComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_invalidateViewState", 
    "_onAvatarReady", 
    "onDestroy", 
    "set_isActive", 
    "set_timeInterval"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Turrets and Guns

### GunReloadBoost.ViewStateComponent._invalidateViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.ViewStateComponent"
}

**Additional Topics:** User Interface, Entities and Components, Security and Validation, Turrets and Guns

### GunReloadBoost.ViewStateComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.ViewStateComponent"
}

**Additional Topics:** Entities and Components, User Interface, Turrets and Guns

### GunReloadBoost.ViewStateComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.ViewStateComponent"
}

**Additional Topics:** User Interface, Damage and Destruction, Entities and Components, Turrets and Guns

### GunReloadBoost.ViewStateComponent.set_isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.ViewStateComponent"
}

**Additional Topics:** User Interface, Entities and Components, Turrets and Guns

### GunReloadBoost.ViewStateComponent.set_timeInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GunReloadBoost.ViewStateComponent"
}

**Additional Topics:** User Interface, Entities and Components, Turrets and Guns

### GunReloadBoost.cached_property

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Turrets and Guns

## Relationships

- GunReloadBoost - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- GunReloadBoost.GunReloadBoost - **INHERITS** -> view_state_component.ViewStateComponent (Runtime class __bases__)
- GunReloadBoost.GunReloadBoost - **DECLARES_METHOD** -> GunReloadBoost.GunReloadBoost.onReloadBoost (Runtime class dictionary)
- GunReloadBoost.cached_property - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- GunReloadBoost.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_PROPERTY** -> GunReloadBoost.IBattleSessionProvider.dynamic (Runtime property descriptor)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_PROPERTY** -> GunReloadBoost.IBattleSessionProvider.battleCache (Runtime property descriptor)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_PROPERTY** -> GunReloadBoost.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.start (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.exit (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_PROPERTY** -> GunReloadBoost.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.stop (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_PROPERTY** -> GunReloadBoost.IBattleSessionProvider.shared (Runtime property descriptor)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_PROPERTY** -> GunReloadBoost.IBattleSessionProvider.invitations (Runtime property descriptor)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.getCtx (Runtime class dictionary)
- GunReloadBoost.IBattleSessionProvider - **DECLARES_METHOD** -> GunReloadBoost.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- GunReloadBoost.ViewStateComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GunReloadBoost.ViewStateComponent - **DECLARES_METHOD** -> GunReloadBoost.ViewStateComponent.set_isActive (Runtime class dictionary)
- GunReloadBoost.ViewStateComponent - **DECLARES_METHOD** -> GunReloadBoost.ViewStateComponent._onAvatarReady (Runtime class dictionary)
- GunReloadBoost.ViewStateComponent - **DECLARES_METHOD** -> GunReloadBoost.ViewStateComponent._invalidateViewState (Runtime class dictionary)
- GunReloadBoost.ViewStateComponent - **DECLARES_METHOD** -> GunReloadBoost.ViewStateComponent.onDestroy (Runtime class dictionary)
- GunReloadBoost.ViewStateComponent - **DECLARES_METHOD** -> GunReloadBoost.ViewStateComponent.set_timeInterval (Runtime class dictionary)