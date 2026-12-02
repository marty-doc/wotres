# AvatarInputHandler.keys_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AvatarInputHandler.keys_handlers
- **Objects:** 40
- **Updated:** 2026-12-02 10:56:41

## Objects

### AvatarInputHandler.keys_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/keys_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CommandMapping", 
    "IBattleSessionProvider", 
    "absolute_import", 
    "lrange", 
    "processAmmoSelection", 
    "replace_none_kwargs"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Controls and Input, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.keys_handlers.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.keys_handlers.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.keys_handlers.lrange

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Progression and Economy

### AvatarInputHandler.keys_handlers.processAmmoSelection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Platform and System Integration

### AvatarInputHandler.keys_handlers.replace_none_kwargs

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

## Relationships

- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.keys_handlers.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.keys_handlers.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.keys_handlers - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- AvatarInputHandler.keys_handlers.replace_none_kwargs - **INHERITS** -> __builtin__.object (Runtime class __bases__)