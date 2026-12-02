# gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds
- **Objects:** 88
- **Updated:** 2026-12-02 11:04:15

## Objects

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/sound_ctrls/stronghold_battle_sounds.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "EQUIPMENT_STAGES", 
    "IBattleSessionProvider", 
    "SoundEvents", 
    "SoundGroups", 
    "SoundPlayer", 
    "SoundPlayersBattleController", 
    "StrongholdBattleSoundController", 
    "TankSoundObjectsIndexes", 
    "VEHICLE_VIEW_STATE", 
    "VehicleStateSoundPlayer", 
    "WWISE", 
    "_AOEZoneSoundPlayer", 
    "_EquipmentSoundPlayer", 
    "_InspireSoundPlayer", 
    "absolute_import", 
    "artefacts", 
    "dependency", 
    "random", 
    "typing", 
    "vehicles"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Client-Server Communication

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Client-Server Communication

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Client-Server Communication

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Client-Server Communication

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Client-Server Communication, Damage and Destruction

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Client-Server Communication

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Client-Server Communication

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.EQUIPMENT_STAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, Clans and Team Play

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.EQUIPMENT_STAGES.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.EQUIPMENT_STAGES"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, Clans and Team Play

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider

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

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Damage and Destruction

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Client-Server Communication

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Damage and Destruction

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Visual Effects

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Ballistics and Shells, Battle Logic, Clans and Team Play

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ARTILLERY_ENTER", 
    "ARTILLERY_EXIT", 
    "ARTILLERY_HIT_NPC", 
    "ARTILLERY_HIT_PC", 
    "EQUIPMENT_ACTIVATED", 
    "EQUIPMENT_PREPARING", 
    "EQUIPMENT_PREPARING_CANSELED", 
    "INSPIRE_END", 
    "INSPIRE_ENTER", 
    "INSPIRE_EXIT", 
    "INSPIRE_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_playSound2D", 
    "_subscribe", 
    "_unsubscribe", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer._playSound2D

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Damage and Destruction

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SoundPlayersBattleController__destroyPlayers", 
    "_initializeSoundPlayers", 
    "_startPlayers", 
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Battle Logic, Sound and Audio, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController._SoundPlayersBattleController__destroyPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Clans and Team Play, Damage and Destruction

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController._initializeSoundPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController._startPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController"
}

**Additional Topics:** Battle Logic, Sound and Audio, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_initializeSoundPlayers", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController._initializeSoundPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.TankSoundObjectsIndexes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CHASSIS", 
    "COUNT", 
    "ENGINE", 
    "GUN", 
    "HIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Clans and Team Play

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_onSwitchViewPoint", 
    "_onVehicleStateUpdated", 
    "_sessionProvider", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer._onSwitchViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Clans and Team Play

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "MAX_DELAY", 
    "MIN_DELAY", 
    "_AOEZoneSoundPlayer__findLongest", 
    "_AOEZoneSoundPlayer__play2DSound", 
    "_AOEZoneSoundPlayer__play3DVehicleSound", 
    "_AOEZoneSoundPlayer__playDamageReceivedSound", 
    "_AOEZoneSoundPlayer__stopDelayPeriod", 
    "_onVehicleStateUpdated", 
    "destroy"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._AOEZoneSoundPlayer__findLongest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (zones)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._AOEZoneSoundPlayer__play2DSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._AOEZoneSoundPlayer__play3DVehicleSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._AOEZoneSoundPlayer__playDamageReceivedSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Damage and Destruction

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._AOEZoneSoundPlayer__stopDelayPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Damage and Destruction

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_EquipmentSoundPlayer__onEquipmentUpdated", 
    "_EquipmentSoundPlayer__playSound", 
    "_EquipmentSoundPlayer__sessionProvider", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
  ]
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, Clans and Team Play

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer._EquipmentSoundPlayer__onEquipmentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, Clans and Team Play

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer._EquipmentSoundPlayer__playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (descrType, soundMap)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, Clans and Team Play

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, Clans and Team Play

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, Clans and Team Play

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STOP_SOURCE_SOUND_DELAY", 
    "_InspireSoundPlayer__stopEvent", 
    "_onVehicleStateUpdated", 
    "destroy"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer._InspireSoundPlayer__stopEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Damage and Destruction

## Relationships

- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer._playSound2D (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer.init (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer._subscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer._unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayer.destroy (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.TankSoundObjectsIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds - **IMPORTS** -> random (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.EQUIPMENT_STAGES - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer.destroy (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.StrongholdBattleSoundController._initializeSoundPlayers (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer._InspireSoundPlayer__stopEvent (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer.destroy (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._InspireSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer._onSwitchViewPoint (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer._subscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer._unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.VehicleStateSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer._subscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer._unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer._EquipmentSoundPlayer__onEquipmentUpdated (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._EquipmentSoundPlayer._EquipmentSoundPlayer__playSound (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds - **IMPORTS** -> items.artefacts (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._AOEZoneSoundPlayer__stopDelayPeriod (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._AOEZoneSoundPlayer__playDamageReceivedSound (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._AOEZoneSoundPlayer__play2DSound (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._AOEZoneSoundPlayer__findLongest (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer.destroy (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds._AOEZoneSoundPlayer._AOEZoneSoundPlayer__play3DVehicleSound (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController._SoundPlayersBattleController__destroyPlayers (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController._startPlayers (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.SoundPlayersBattleController._initializeSoundPlayers (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.stronghold_battle_sounds - **IMPORTS** -> BigWorld (Runtime module namespace reference)