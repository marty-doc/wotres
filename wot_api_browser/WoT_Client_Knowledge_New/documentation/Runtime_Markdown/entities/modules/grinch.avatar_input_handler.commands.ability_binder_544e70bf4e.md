# grinch.avatar_input_handler.commands.ability_binder

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/grinch.avatar_input_handler.commands.ability_binder
- **Objects:** 41
- **Updated:** 2026-12-02 11:00:08

## Objects

### grinch.avatar_input_handler.commands.ability_binder

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/avatar_input_handler/commands/ability_binder.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ABILITY_COMMANDS", 
    "AbilityBinderCommand", 
    "BigWorld", 
    "CommandMapping", 
    "IBattleSessionProvider", 
    "InputHandlerCommand", 
    "Keys", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.AbilityBinderCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "guiSessionProvider", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.AbilityBinderCommand.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.AbilityBinderCommand"
}

**Additional Topics:** Events and Handlers, Controls and Input, Equipment and Consumables

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider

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

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Controls and Input, Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.avatar_input_handler.commands.ability_binder.InputHandlerCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "handleKeyEvent"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### grinch.avatar_input_handler.commands.ability_binder.InputHandlerCommand.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.InputHandlerCommand"
}

**Additional Topics:** Events and Handlers, Controls and Input, Equipment and Consumables

## Relationships

- grinch.avatar_input_handler.commands.ability_binder - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.avatar_input_handler.commands.ability_binder - **IMPORTS** -> Keys (Runtime module namespace reference)
- grinch.avatar_input_handler.commands.ability_binder.AbilityBinderCommand - **INHERITS** -> AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- grinch.avatar_input_handler.commands.ability_binder.AbilityBinderCommand - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.AbilityBinderCommand.handleKeyEvent (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.InputHandlerCommand - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- grinch.avatar_input_handler.commands.ability_binder.InputHandlerCommand - **DECLARES_METHOD** -> grinch.avatar_input_handler.commands.ability_binder.InputHandlerCommand.handleKeyEvent (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- grinch.avatar_input_handler.commands.ability_binder - **IMPORTS** -> BigWorld (Runtime module namespace reference)