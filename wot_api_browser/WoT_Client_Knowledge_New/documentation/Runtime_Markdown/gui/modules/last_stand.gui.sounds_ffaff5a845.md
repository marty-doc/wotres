# last_stand.gui.sounds

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.sounds
- **Objects:** 71
- **Updated:** 2026-12-02 11:21:36

## Objects

### last_stand.gui.sounds

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/sounds/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "ComponentsHolder", 
    "IBattleSessionProvider", 
    "LSArenaPhasesComponent", 
    "SoundComponentBase", 
    "SoundGroups", 
    "absolute_import", 
    "arena_components", 
    "dependency", 
    "getSound2D", 
    "getSoundNotifications", 
    "ls_sound_controller", 
    "playSound", 
    "playVoiceover", 
    "sound_constants", 
    "vehicle_components", 
    "voiceovers"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### last_stand.gui.sounds.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.ComponentsHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addComponents", 
    "call", 
    "onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.ComponentsHolder.addComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.ComponentsHolder"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.ComponentsHolder.call

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.ComponentsHolder"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.ComponentsHolder.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.ComponentsHolder"
}

**Additional Topics:** Entities and Components, Sound and Audio, Equipment and Consumables

### last_stand.gui.sounds.ComponentsHolder.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.ComponentsHolder"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.IBattleSessionProvider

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

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables

### last_stand.gui.sounds.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### last_stand.gui.sounds.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables

### last_stand.gui.sounds.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables

### last_stand.gui.sounds.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Social Features and Communication

### last_stand.gui.sounds.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Controls and Input

### last_stand.gui.sounds.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Security and Validation

### last_stand.gui.sounds.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Replays and Battle Recording

### last_stand.gui.sounds.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables

### last_stand.gui.sounds.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

### last_stand.gui.sounds.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### last_stand.gui.sounds.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.sounds.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### last_stand.gui.sounds.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.sounds.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.sounds.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.sounds.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Vehicles

### last_stand.gui.sounds.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Visual Effects, Equipment and Consumables

### last_stand.gui.sounds.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Ballistics and Shells, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.LSArenaPhasesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_onAvatarReady", 
    "_onBattleLoading", 
    "_setupEnvironment", 
    "cleanBCMarkers", 
    "getInstance", 
    "hideVehicleOnMinimap", 
    "isLastPhase", 
    "onCleanBCMarkersRequested", 
    "onDestroy", 
    "onHideVehicleOnMinimap", 
    "onPhaseChanged", 
    "onPhaseTimeChanged", 
    "set_activeEnvironment", 
    "set_activePhase", 
    "set_isBCMarkersCleanupEnabled", 
    "set_timeLeft"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.LSArenaPhasesComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.LSArenaPhasesComponent._onBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.LSArenaPhasesComponent._setupEnvironment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.LSArenaPhasesComponent.cleanBCMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.LSArenaPhasesComponent.getInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.LSArenaPhasesComponent.hideVehicleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.LSArenaPhasesComponent.isLastPhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.LSArenaPhasesComponent.onCleanBCMarkersRequested

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Entities and Components

### last_stand.gui.sounds.LSArenaPhasesComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Entities and Components

### last_stand.gui.sounds.LSArenaPhasesComponent.onHideVehicleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.LSArenaPhasesComponent.onPhaseChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.LSArenaPhasesComponent.onPhaseTimeChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.LSArenaPhasesComponent.set_activeEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.LSArenaPhasesComponent.set_activePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.LSArenaPhasesComponent.set_timeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.SoundComponentBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_sessionProvider", 
    "arenaPhases", 
    "clearAndDestroy", 
    "lsBattleGuiCtrl", 
    "onAvatarReady", 
    "onDestroy", 
    "parent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.SoundComponentBase.arenaPhases

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.SoundComponentBase"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.SoundComponentBase.clearAndDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.SoundComponentBase"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.SoundComponentBase.lsBattleGuiCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.SoundComponentBase"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.SoundComponentBase.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.SoundComponentBase"
}

**Additional Topics:** Entities and Components, Sound and Audio, Equipment and Consumables

### last_stand.gui.sounds.SoundComponentBase.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.SoundComponentBase"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.SoundComponentBase.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.SoundComponentBase"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.getSound2D

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### last_stand.gui.sounds.getSoundNotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (avatar=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### last_stand.gui.sounds.playSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### last_stand.gui.sounds.playVoiceover

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (voiceover)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

## Relationships

- last_stand.gui.sounds - **IMPORTS** -> last_stand.gui.sounds.ls_sound_controller (Runtime module namespace reference)
- last_stand.gui.sounds - **IMPORTS** -> last_stand.gui.sounds.voiceovers (Runtime module namespace reference)
- last_stand.gui.sounds - **IMPORTS** -> last_stand.gui.sounds.vehicle_components (Runtime module namespace reference)
- last_stand.gui.sounds - **IMPORTS** -> last_stand.gui.sounds.sound_constants (Runtime module namespace reference)
- last_stand.gui.sounds - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.sounds.SoundComponentBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.SoundComponentBase - **DECLARES_PROPERTY** -> last_stand.gui.sounds.SoundComponentBase.parent (Runtime property descriptor)
- last_stand.gui.sounds.SoundComponentBase - **DECLARES_METHOD** -> last_stand.gui.sounds.SoundComponentBase.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.SoundComponentBase - **DECLARES_PROPERTY** -> last_stand.gui.sounds.SoundComponentBase.arenaPhases (Runtime property descriptor)
- last_stand.gui.sounds.SoundComponentBase - **DECLARES_METHOD** -> last_stand.gui.sounds.SoundComponentBase.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.SoundComponentBase - **DECLARES_PROPERTY** -> last_stand.gui.sounds.SoundComponentBase.lsBattleGuiCtrl (Runtime property descriptor)
- last_stand.gui.sounds.SoundComponentBase - **DECLARES_METHOD** -> last_stand.gui.sounds.SoundComponentBase.clearAndDestroy (Runtime class dictionary)
- last_stand.gui.sounds.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.sounds.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.sounds.ComponentsHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.ComponentsHolder - **DECLARES_METHOD** -> last_stand.gui.sounds.ComponentsHolder.addComponents (Runtime class dictionary)
- last_stand.gui.sounds.ComponentsHolder - **DECLARES_METHOD** -> last_stand.gui.sounds.ComponentsHolder.call (Runtime class dictionary)
- last_stand.gui.sounds.ComponentsHolder - **DECLARES_METHOD** -> last_stand.gui.sounds.ComponentsHolder.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.ComponentsHolder - **DECLARES_METHOD** -> last_stand.gui.sounds.ComponentsHolder.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.sounds.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.LSArenaPhasesComponent.cleanBCMarkers (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.LSArenaPhasesComponent.onPhaseTimeChanged (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.LSArenaPhasesComponent.set_activeEnvironment (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.LSArenaPhasesComponent.onCleanBCMarkersRequested (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.LSArenaPhasesComponent.onHideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.LSArenaPhasesComponent._onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.LSArenaPhasesComponent.onPhaseChanged (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.LSArenaPhasesComponent._setupEnvironment (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.LSArenaPhasesComponent.set_activePhase (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.LSArenaPhasesComponent.getInstance (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.LSArenaPhasesComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.LSArenaPhasesComponent._onBattleLoading (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.LSArenaPhasesComponent.set_timeLeft (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.LSArenaPhasesComponent.hideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.sounds.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.LSArenaPhasesComponent.isLastPhase (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.sounds.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.sounds.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.sounds.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.sounds.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.sounds.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.sounds.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.sounds.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.sounds - **IMPORTS** -> last_stand.gui.sounds.arena_components (Runtime module namespace reference)
- last_stand.gui.sounds - **IMPORTS** -> SoundGroups (Runtime module namespace reference)