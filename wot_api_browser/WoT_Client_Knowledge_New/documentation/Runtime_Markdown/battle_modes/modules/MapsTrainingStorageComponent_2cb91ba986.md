# MapsTrainingStorageComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/MapsTrainingStorageComponent
- **Objects:** 41
- **Updated:** 2026-12-02 10:56:59

## Objects

### MapsTrainingStorageComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/MapsTrainingStorageComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "IBattleSessionProvider", 
    "MapsTrainingStorageComponent", 
    "VEHICLE_CLASSES_ORDER", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### MapsTrainingStorageComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### MapsTrainingStorageComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### MapsTrainingStorageComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### MapsTrainingStorageComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### MapsTrainingStorageComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### MapsTrainingStorageComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### MapsTrainingStorageComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, Equipment and Consumables

### MapsTrainingStorageComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### MapsTrainingStorageComponent.MapsTrainingStorageComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getGlobalGoal", 
    "sessionProvider", 
    "set_globalGoals", 
    "set_localGoal"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.MapsTrainingStorageComponent.getGlobalGoal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.MapsTrainingStorageComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.MapsTrainingStorageComponent.set_globalGoals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.MapsTrainingStorageComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### MapsTrainingStorageComponent.MapsTrainingStorageComponent.set_localGoal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "MapsTrainingStorageComponent.MapsTrainingStorageComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- MapsTrainingStorageComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- MapsTrainingStorageComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> MapsTrainingStorageComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> MapsTrainingStorageComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> MapsTrainingStorageComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.start (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> MapsTrainingStorageComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> MapsTrainingStorageComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> MapsTrainingStorageComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider - **DECLARES_METHOD** -> MapsTrainingStorageComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- MapsTrainingStorageComponent.MapsTrainingStorageComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- MapsTrainingStorageComponent.MapsTrainingStorageComponent - **DECLARES_METHOD** -> MapsTrainingStorageComponent.MapsTrainingStorageComponent.set_globalGoals (Runtime class dictionary)
- MapsTrainingStorageComponent.MapsTrainingStorageComponent - **DECLARES_METHOD** -> MapsTrainingStorageComponent.MapsTrainingStorageComponent.getGlobalGoal (Runtime class dictionary)
- MapsTrainingStorageComponent.MapsTrainingStorageComponent - **DECLARES_METHOD** -> MapsTrainingStorageComponent.MapsTrainingStorageComponent.set_localGoal (Runtime class dictionary)
- MapsTrainingStorageComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)