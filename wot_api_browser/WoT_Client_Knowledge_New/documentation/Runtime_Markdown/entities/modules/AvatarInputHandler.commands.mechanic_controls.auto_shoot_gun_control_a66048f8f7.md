# AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control
- **Objects:** 46
- **Updated:** 2026-12-02 10:56:40

## Objects

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/commands/mechanic_controls/auto_shoot_gun_control.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AUTO_SHOOT_DEV_KEYS", 
    "AutoShootDevCommand", 
    "DevAutoShootGunControl", 
    "IBattleSessionProvider", 
    "InputHandlerCommand", 
    "Keys", 
    "absolute_import", 
    "createAutoShootGunControl", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.AUTO_SHOOT_DEV_KEYS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.AutoShootDevCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CLAMP_BURST", 
    "RATE_DOWN", 
    "RATE_SPEED_DOWN", 
    "RATE_SPEED_UP", 
    "RATE_UP", 
    "RESET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.AutoShootDevCommand._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.AutoShootDevCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.DevAutoShootGunControl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_DevAutoShootGunControl__handleDevKeyEvent", 
    "_DevAutoShootGunControl__sessionProvider", 
    "_KEY_TO_COMMAND_MAP", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.DevAutoShootGunControl._DevAutoShootGunControl__handleDevKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.DevAutoShootGunControl"
}

**Additional Topics:** Events and Handlers, Controls and Input, Equipment and Consumables

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.DevAutoShootGunControl.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.DevAutoShootGunControl"
}

**Additional Topics:** Events and Handlers, Controls and Input, Equipment and Consumables

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider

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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Controls and Input, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.InputHandlerCommand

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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.InputHandlerCommand.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.InputHandlerCommand"
}

**Additional Topics:** Events and Handlers, Controls and Input, Equipment and Consumables

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.createAutoShootGunControl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*_, **__)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

## Relationships

- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.AutoShootDevCommand - **INHERITS** -> enum.Enum (Runtime class __bases__)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.AutoShootDevCommand - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.AutoShootDevCommand._member_type_ (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.DevAutoShootGunControl - **INHERITS** -> AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.DevAutoShootGunControl - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.DevAutoShootGunControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.DevAutoShootGunControl - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.DevAutoShootGunControl._DevAutoShootGunControl__handleDevKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control - **IMPORTS** -> Keys (Runtime module namespace reference)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.InputHandlerCommand - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.InputHandlerCommand - **DECLARES_METHOD** -> AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.InputHandlerCommand.handleKeyEvent (Runtime class dictionary)