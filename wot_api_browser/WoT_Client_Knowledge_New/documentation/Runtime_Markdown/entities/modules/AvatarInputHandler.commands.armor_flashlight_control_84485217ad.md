# AvatarInputHandler.commands.armor_flashlight_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AvatarInputHandler.commands.armor_flashlight_control
- **Objects:** 41
- **Updated:** 2026-12-02 10:56:40

## Objects

### AvatarInputHandler.commands.armor_flashlight_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/commands/armor_flashlight_control.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ArmorFlashlightControl", 
    "CommandMapping", 
    "IBattleSessionProvider", 
    "InputHandlerCommand", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Armor and Protection, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.commands.armor_flashlight_control.ArmorFlashlightControl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_ArmorFlashlightControl__guiSessionProvider", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

**Additional Topics:** Armor and Protection, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.commands.armor_flashlight_control.ArmorFlashlightControl.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.ArmorFlashlightControl"
}

**Additional Topics:** Events and Handlers, Controls and Input, Armor and Protection, Equipment and Consumables

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider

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

**Additional Topics:** Armor and Protection, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Armor and Protection, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Damage and Destruction, Equipment and Consumables

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Armor and Protection, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Armor and Protection, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Controls and Input, Armor and Protection, Battle Logic, Equipment and Consumables

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Armor and Protection, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Client-Server Communication, Equipment and Consumables

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Damage and Destruction, Equipment and Consumables

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Visual Effects, Equipment and Consumables

### AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Ballistics and Shells, Battle Logic, Equipment and Consumables

### AvatarInputHandler.commands.armor_flashlight_control.InputHandlerCommand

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

**Additional Topics:** Armor and Protection, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.commands.armor_flashlight_control.InputHandlerCommand.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.armor_flashlight_control.InputHandlerCommand"
}

**Additional Topics:** Events and Handlers, Controls and Input, Armor and Protection, Equipment and Consumables

## Relationships

- AvatarInputHandler.commands.armor_flashlight_control.InputHandlerCommand - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- AvatarInputHandler.commands.armor_flashlight_control.InputHandlerCommand - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.InputHandlerCommand.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.commands.armor_flashlight_control.ArmorFlashlightControl - **INHERITS** -> AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.commands.armor_flashlight_control.ArmorFlashlightControl - **DECLARES_METHOD** -> AvatarInputHandler.commands.armor_flashlight_control.ArmorFlashlightControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.armor_flashlight_control - **IMPORTS** -> CommandMapping (Runtime module namespace reference)