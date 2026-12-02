# GrinchFreezer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/GrinchFreezer
- **Objects:** 52
- **Updated:** 2026-12-02 10:56:52

## Objects

### GrinchFreezer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchFreezer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "DynamicScriptComponent", 
    "GrinchFreezer", 
    "IBattleSessionProvider", 
    "absolute_import", 
    "dependency"
  ]
}

### GrinchFreezer.DynamicScriptComponent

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

**Additional Topics:** Entities and Components, User Interface

### GrinchFreezer.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchFreezer.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchFreezer.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchFreezer.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchFreezer.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchFreezer.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchFreezer.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchFreezer.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchFreezer.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### GrinchFreezer.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchFreezer.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchFreezer.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### GrinchFreezer.GrinchFreezer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_GrinchFreezer__guiSessionProvider", 
    "_GrinchFreezer__isCurrPlayerVehUnderFreezing", 
    "_GrinchFreezer__tryToCloseNotification", 
    "_GrinchFreezer__tryToShowNotification", 
    "onDestroy", 
    "set_currFreezerVehID"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### GrinchFreezer.GrinchFreezer._GrinchFreezer__isCurrPlayerVehUnderFreezing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.GrinchFreezer"
}

### GrinchFreezer.GrinchFreezer._GrinchFreezer__tryToCloseNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.GrinchFreezer"
}

**Additional Topics:** Social Features and Communication

### GrinchFreezer.GrinchFreezer._GrinchFreezer__tryToShowNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.GrinchFreezer"
}

**Additional Topics:** Social Features and Communication

### GrinchFreezer.GrinchFreezer.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.GrinchFreezer"
}

**Additional Topics:** Damage and Destruction

### GrinchFreezer.GrinchFreezer.set_currFreezerVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevVal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.GrinchFreezer"
}

### GrinchFreezer.IBattleSessionProvider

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

**Additional Topics:** Battle Logic

### GrinchFreezer.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### GrinchFreezer.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction

### GrinchFreezer.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### GrinchFreezer.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### GrinchFreezer.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### GrinchFreezer.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### GrinchFreezer.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### GrinchFreezer.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### GrinchFreezer.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### GrinchFreezer.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### GrinchFreezer.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### GrinchFreezer.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Social Features and Communication

### GrinchFreezer.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Security and Validation, Vehicles

### GrinchFreezer.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### GrinchFreezer.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### GrinchFreezer.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### GrinchFreezer.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### GrinchFreezer.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### GrinchFreezer.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### GrinchFreezer.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### GrinchFreezer.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### GrinchFreezer.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives

### GrinchFreezer.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### GrinchFreezer.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Vehicles

### GrinchFreezer.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### GrinchFreezer.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### GrinchFreezer.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### GrinchFreezer.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### GrinchFreezer.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### GrinchFreezer.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### GrinchFreezer.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### GrinchFreezer.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components

### GrinchFreezer.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### GrinchFreezer.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### GrinchFreezer.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchFreezer.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Vehicles

## Relationships

- GrinchFreezer.GrinchFreezer - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchFreezer.GrinchFreezer - **DECLARES_METHOD** -> GrinchFreezer.GrinchFreezer._GrinchFreezer__isCurrPlayerVehUnderFreezing (Runtime class dictionary)
- GrinchFreezer.GrinchFreezer - **DECLARES_METHOD** -> GrinchFreezer.GrinchFreezer._GrinchFreezer__tryToShowNotification (Runtime class dictionary)
- GrinchFreezer.GrinchFreezer - **DECLARES_METHOD** -> GrinchFreezer.GrinchFreezer._GrinchFreezer__tryToCloseNotification (Runtime class dictionary)
- GrinchFreezer.GrinchFreezer - **DECLARES_METHOD** -> GrinchFreezer.GrinchFreezer.set_currFreezerVehID (Runtime class dictionary)
- GrinchFreezer.GrinchFreezer - **DECLARES_METHOD** -> GrinchFreezer.GrinchFreezer.onDestroy (Runtime class dictionary)
- GrinchFreezer - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- GrinchFreezer.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_PROPERTY** -> GrinchFreezer.IBattleSessionProvider.dynamic (Runtime property descriptor)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_PROPERTY** -> GrinchFreezer.IBattleSessionProvider.battleCache (Runtime property descriptor)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_PROPERTY** -> GrinchFreezer.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.start (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.exit (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_PROPERTY** -> GrinchFreezer.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.stop (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_PROPERTY** -> GrinchFreezer.IBattleSessionProvider.shared (Runtime property descriptor)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_PROPERTY** -> GrinchFreezer.IBattleSessionProvider.invitations (Runtime property descriptor)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.getCtx (Runtime class dictionary)
- GrinchFreezer.IBattleSessionProvider - **DECLARES_METHOD** -> GrinchFreezer.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- GrinchFreezer.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchFreezer.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchFreezer.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchFreezer.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchFreezer.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchFreezer.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchFreezer.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchFreezer.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchFreezer.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchFreezer.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchFreezer.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchFreezer.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchFreezer.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchFreezer.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchFreezer.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchFreezer.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchFreezer.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchFreezer - **IMPORTS** -> BigWorld (Runtime module namespace reference)