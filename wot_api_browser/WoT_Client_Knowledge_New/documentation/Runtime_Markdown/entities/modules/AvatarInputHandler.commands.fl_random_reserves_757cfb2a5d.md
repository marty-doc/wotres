# AvatarInputHandler.commands.fl_random_reserves

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AvatarInputHandler.commands.fl_random_reserves
- **Objects:** 42
- **Updated:** 2026-12-02 10:56:40

## Objects

### AvatarInputHandler.commands.fl_random_reserves

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/commands/fl_random_reserves.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CommandMapping", 
    "FLRandomReserves", 
    "IBattleSessionProvider", 
    "InputHandlerCommand", 
    "absolute_import", 
    "dependency", 
    "randomReservesEvents"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.FLRandomReserves

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_FLRandomReserves__FIRST_RESERVE_INDEX", 
    "_FLRandomReserves__SECOND_RESERVE_INDEX", 
    "_FLRandomReserves__guiSessionProvider", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.FLRandomReserves.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.FLRandomReserves"
}

**Additional Topics:** Events and Handlers, Controls and Input, Equipment and Consumables

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider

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

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Controls and Input, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.fl_random_reserves.InputHandlerCommand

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

### AvatarInputHandler.commands.fl_random_reserves.InputHandlerCommand.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.InputHandlerCommand"
}

**Additional Topics:** Events and Handlers, Controls and Input, Equipment and Consumables

### AvatarInputHandler.commands.fl_random_reserves.randomReservesEvents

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

**Additional Topics:** Events and Handlers, Equipment and Consumables, Controls and Input

## Relationships

- AvatarInputHandler.commands.fl_random_reserves - **EXPOSES_RUNTIME_INSTANCE** -> ReservesEvents.ReservesEvents (Instance found in module global namespace)
- AvatarInputHandler.commands.fl_random_reserves - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.commands.fl_random_reserves.FLRandomReserves - **INHERITS** -> AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.commands.fl_random_reserves.FLRandomReserves - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.FLRandomReserves.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.InputHandlerCommand - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- AvatarInputHandler.commands.fl_random_reserves.InputHandlerCommand - **DECLARES_METHOD** -> AvatarInputHandler.commands.fl_random_reserves.InputHandlerCommand.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves - **IMPORTS** -> CommandMapping (Runtime module namespace reference)