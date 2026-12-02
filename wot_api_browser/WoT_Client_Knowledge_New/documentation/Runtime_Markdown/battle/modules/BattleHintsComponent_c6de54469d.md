# BattleHintsComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/BattleHintsComponent
- **Objects:** 43
- **Updated:** 2026-12-02 10:56:43

## Objects

### BattleHintsComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/BattleHintsComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BattleHintsComponent", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.BattleHintsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "hideHint", 
    "removeHint", 
    "sessionProvider", 
    "showHint"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.BattleHintsComponent.hideHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hintName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.BattleHintsComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.BattleHintsComponent.removeHint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.BattleHintsComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.BattleHintsComponent.showHint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.BattleHintsComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.DynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "cell", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.PyDynamicComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.IBattleSessionProvider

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### BattleHintsComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### BattleHintsComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### BattleHintsComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### BattleHintsComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### BattleHintsComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### BattleHintsComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### BattleHintsComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### BattleHintsComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### BattleHintsComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### BattleHintsComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### BattleHintsComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### BattleHintsComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### BattleHintsComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleHintsComponent.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### BattleHintsComponent._logger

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- BattleHintsComponent - **IMPORTS** -> logging (Runtime module namespace reference)
- BattleHintsComponent - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- BattleHintsComponent.DynamicScriptComponent - **INHERITS** -> __builtin__.PyDynamicComponent (Runtime class __bases__)
- BattleHintsComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- BattleHintsComponent - **IMPORTS** -> typing (Runtime module namespace reference)
- BattleHintsComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> BattleHintsComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> BattleHintsComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> BattleHintsComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.start (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> BattleHintsComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> BattleHintsComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> BattleHintsComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- BattleHintsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> BattleHintsComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- BattleHintsComponent.BattleHintsComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- BattleHintsComponent.BattleHintsComponent - **DECLARES_METHOD** -> BattleHintsComponent.BattleHintsComponent.removeHint (Runtime class dictionary)
- BattleHintsComponent.BattleHintsComponent - **DECLARES_METHOD** -> BattleHintsComponent.BattleHintsComponent.hideHint (Runtime class dictionary)
- BattleHintsComponent.BattleHintsComponent - **DECLARES_METHOD** -> BattleHintsComponent.BattleHintsComponent.showHint (Runtime class dictionary)