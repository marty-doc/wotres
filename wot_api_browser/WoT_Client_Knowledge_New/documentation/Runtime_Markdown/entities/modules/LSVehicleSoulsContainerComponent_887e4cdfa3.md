# LSVehicleSoulsContainerComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LSVehicleSoulsContainerComponent
- **Objects:** 52
- **Updated:** 2026-12-02 10:56:58

## Objects

### LSVehicleSoulsContainerComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSVehicleSoulsContainerComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "DynamicScriptComponent", 
    "Event", 
    "IBattleSessionProvider", 
    "LSSoulsChangeReason", 
    "LSVehicleSoulsContainerComponent", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.DynamicScriptComponent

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

### LSVehicleSoulsContainerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoulsContainerComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoulsContainerComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoulsContainerComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoulsContainerComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider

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

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### LSVehicleSoulsContainerComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### LSVehicleSoulsContainerComponent.LSSoulsChangeReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CAPACITY", 
    "CHEAT", 
    "COLLECTOR", 
    "COLLECTOR_RESET", 
    "EQUIPMENT_USED", 
    "INITIAL_GRANT", 
    "PHASE_PROGRESS", 
    "PHASE_START", 
    "PICK_UP", 
    "RESPAWN", 
    "VEHICLE_DEATH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_onAvatarReady", 
    "guiSessionProvider", 
    "onDestroy", 
    "set_capacity", 
    "set_lastCollected"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent.set_capacity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent.set_lastCollected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- LSVehicleSoulsContainerComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleSoulsContainerComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleSoulsContainerComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleSoulsContainerComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleSoulsContainerComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleSoulsContainerComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleSoulsContainerComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleSoulsContainerComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleSoulsContainerComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleSoulsContainerComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- LSVehicleSoulsContainerComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.start (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent.set_capacity (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent.onDestroy (Runtime class dictionary)
- LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent - **DECLARES_METHOD** -> LSVehicleSoulsContainerComponent.LSVehicleSoulsContainerComponent.set_lastCollected (Runtime class dictionary)
- LSVehicleSoulsContainerComponent - **IMPORTS** -> Event (Runtime module namespace reference)
- LSVehicleSoulsContainerComponent.LSSoulsChangeReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)