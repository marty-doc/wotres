# gui.battle_control.controllers.consumables.opt_device_in_battle

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.battle_control.controllers.consumables.opt_device_in_battle
- **Objects:** 77
- **Updated:** 2026-12-02 11:04:02

## Objects

### gui.battle_control.controllers.consumables.opt_device_in_battle

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BattleReplay", 
    "DevicesSound", 
    "IBattleSessionProvider", 
    "ImprovedConfiguration", 
    "OPT_DEVICE_USED", 
    "OptDeviceInBattle", 
    "R", 
    "ResurrectionOptDeviceInBattle", 
    "SoundGroups", 
    "StillStillOptDeviceInBattle", 
    "StillVehicleOptionalDevice", 
    "VEHICLE_DEVICE_INDICES", 
    "_getDescriptor", 
    "absolute_import", 
    "backport", 
    "createOptDeviceInBattle", 
    "dependency", 
    "functools", 
    "nations", 
    "skipOnRewind", 
    "text_styles", 
    "vehicles"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic

### gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DevicesSound__camoNetEvents", 
    "_DevicesSound__enabled", 
    "_DevicesSound__eventsMap", 
    "_DevicesSound__resurrectionEventsMap", 
    "_DevicesSound__stereoEvents", 
    "arenaPeriodChange", 
    "playResurrectionSound", 
    "playSound", 
    "setEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.arenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound"
}

**Additional Topics:** Battle Logic

### gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.playResurrectionSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, resurrectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, deviceID, isOn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider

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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_readConfig", 
    "ammoBayReduceFineFactor", 
    "engineReduceFineFactor", 
    "extraName"
  ], 
  "bases": [
    "items.artefacts.StaticOptionalDevice"
  ]
}

**Additional Topics:** Resources and Configuration

### gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration"
}

**Additional Topics:** Resources and Configuration

### gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration.extraName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration"
}

**Additional Topics:** Resources and Configuration

### gui.battle_control.controllers.consumables.opt_device_in_battle.OPT_DEVICE_USED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

OPT_DEVICE_USED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "apply", 
    "deviceID", 
    "getBattleStatus", 
    "getDescriptor", 
    "getIntCD", 
    "getStatus", 
    "isNeedGlow", 
    "isUsed", 
    "sessionProvider", 
    "updateStatus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.deviceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getBattleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.isNeedGlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.isUsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.updateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getModules", 
    "apply", 
    "getBattleStatus", 
    "getStatus", 
    "isNeedGlow", 
    "isResurrectionDeviceEnable", 
    "isUsed"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle._getModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.getBattleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.isNeedGlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.isResurrectionDeviceEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deviceName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.isUsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillStillOptDeviceInBattle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "apply"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillStillOptDeviceInBattle.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.StillStillOptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_checkAspect", 
    "_readConfig", 
    "activateWhenStillSec", 
    "transformFactors", 
    "updateFactorsDictWithTransformed", 
    "updateVehicleAttrFactorsForAspect"
  ], 
  "bases": [
    "items.artefacts.StaticOptionalDevice"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice._checkAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aspect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice._readConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlCtx, scriptSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice.transformFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice.updateFactorsDictWithTransformed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factorsDict, transformedFactors)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice.updateVehicleAttrFactorsForAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle._getDescriptor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (deviceID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.createOptDeviceInBattle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (deviceID, status)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.skipOnRewind

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle - **INHERITS** -> gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle._getModules (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.getBattleStatus (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.isResurrectionDeviceEnable (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.isUsed (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.getStatus (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.isNeedGlow (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.apply (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle - **IMPORTS** -> functools (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_in_battle - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_in_battle - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_in_battle - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration - **INHERITS** -> items.artefacts.StaticOptionalDevice (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration.extraName (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration._readConfig (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.isNeedGlow (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getIntCD (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getBattleStatus (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.isUsed (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getStatus (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getDescriptor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.apply (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.updateStatus (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.deviceID (Runtime property descriptor)
- gui.battle_control.controllers.consumables.opt_device_in_battle - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice - **INHERITS** -> items.artefacts.StaticOptionalDevice (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice.updateFactorsDictWithTransformed (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice._checkAspect (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice.transformFactors (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice._readConfig (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_in_battle - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.setEnabled (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.arenaPeriodChange (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.playResurrectionSound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.playSound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillStillOptDeviceInBattle - **INHERITS** -> gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillStillOptDeviceInBattle - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.StillStillOptDeviceInBattle.apply (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)