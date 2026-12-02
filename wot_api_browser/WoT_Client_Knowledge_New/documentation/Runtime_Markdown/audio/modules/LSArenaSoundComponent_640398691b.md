# LSArenaSoundComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/LSArenaSoundComponent
- **Objects:** 148
- **Updated:** 2026-12-02 10:56:55

## Objects

### LSArenaSoundComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSArenaSoundComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BATTLE_CTRL_ID", 
    "BATTLE_FINISH", 
    "BATTLE_START", 
    "BOTS_SPAWN", 
    "BigWorld", 
    "ComponentsHolder", 
    "DifficultyState", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "INVALID_PHASE", 
    "LSArenaPhasesComponent", 
    "LSArenaSoundComponent", 
    "LSBattleMusic", 
    "LSConvoySounds", 
    "LSEquipmentPanelSounds", 
    "LSPersonalDeathZoneSounds", 
    "LSPostMortemSounds", 
    "LSStaticDeathZoneSounds", 
    "LSTeamFightVoiceovers", 
    "LSVoiceovers", 
    "SoundGroups", 
    "WWISE", 
    "_ARENA_SOUND_COMPONENTS", 
    "_LS_MODE_WORLD", 
    "_PHASE_END_WARNING_TIME_OFFSET", 
    "_PHASE_END_WARNING_TIME_OFFSET_DELTA", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "playSound"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.ARENA_PERIOD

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.BATTLE_CTRL_ID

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.BATTLE_FINISH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_gameplay_stop

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.BATTLE_START

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_gameplay_start

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.ComponentsHolder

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.ComponentsHolder.addComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.ComponentsHolder"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.ComponentsHolder.call

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.ComponentsHolder"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.ComponentsHolder.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.ComponentsHolder"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### LSArenaSoundComponent.ComponentsHolder.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.ComponentsHolder"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.DifficultyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GROUP", 
    "VALUE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.DifficultyState.VALUE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.DifficultyState"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.DynamicScriptComponent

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### LSArenaSoundComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### LSArenaSoundComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### LSArenaSoundComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, User Interface, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Ballistics and Shells, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.INVALID_PHASE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaPhasesComponent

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaPhasesComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaPhasesComponent._onBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaPhasesComponent._setupEnvironment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaPhasesComponent.cleanBCMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaPhasesComponent.getInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaPhasesComponent.hideVehicleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaPhasesComponent.isLastPhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaPhasesComponent.onCleanBCMarkersRequested

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.LSArenaPhasesComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.LSArenaPhasesComponent.onHideVehicleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaPhasesComponent.onPhaseChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaPhasesComponent.onPhaseTimeChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaPhasesComponent.set_activeEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaPhasesComponent.set_activePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaPhasesComponent.set_timeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaSoundComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_onArenaPeriodChaned", 
    "_onAvatarReady", 
    "_onPhaseChanged", 
    "_onPhaseTimeChanged", 
    "_sessionProvider", 
    "_setPhaseStates", 
    "lsBattleGuiCtrl", 
    "onBotCreated", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaSoundComponent._onArenaPeriodChaned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaSoundComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaSoundComponent._onPhaseChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaPhases)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaSoundComponent._onPhaseTimeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft, _, lastPhase, isTimerAlarmEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaSoundComponent._setPhaseStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activePhase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaSoundComponent.lsBattleGuiCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaSoundComponent.onBotCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSArenaSoundComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.LSBattleMusic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_changeMusicByEnemiesInfo", 
    "_onEnemiesInfoChanged", 
    "_playMusic", 
    "onAvatarReady", 
    "onDestroy", 
    "onPhaseChanged"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSBattleMusic._changeMusicByEnemiesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSBattleMusic"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSBattleMusic._onEnemiesInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSBattleMusic"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSBattleMusic._playMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSBattleMusic"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSBattleMusic.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSBattleMusic"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSBattleMusic.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSBattleMusic"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.LSBattleMusic.onPhaseChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSBattleMusic"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSConvoySounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CONVOY_PROGRESS_FINISH_VALUE", 
    "CONVOY_PROGRESS_START_VALUE", 
    "_onConvoyDistanceIndicatorChanged", 
    "_onConvoyStatusChanged", 
    "onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSConvoySounds._onConvoyDistanceIndicatorChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSConvoySounds"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSConvoySounds._onConvoyStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSConvoySounds"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSConvoySounds.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSConvoySounds"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSConvoySounds.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSConvoySounds"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.LSEquipmentPanelSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ACTIVE_EQUIPMENT_STAGES", 
    "_checkEquipmentState", 
    "_clearCB", 
    "_getPlayerVehicleSoulsContainer", 
    "_isAbilityReady", 
    "_isEmptySlot", 
    "_isLSEquipment", 
    "_isPlayerAlive", 
    "_onEquipmentUpdated", 
    "_onHandleEquipmentPressed", 
    "_onSoulsChanged", 
    "_onVehicleStateUpdated", 
    "_play", 
    "_playOnNextTick", 
    "_updateAbilities", 
    "onAvatarReady", 
    "onDestroy", 
    "vehicle"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Entities and Components

### LSArenaSoundComponent.LSEquipmentPanelSounds._checkEquipmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Entities and Components

### LSArenaSoundComponent.LSEquipmentPanelSounds._clearCB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Entities and Components

### LSArenaSoundComponent.LSEquipmentPanelSounds._getPlayerVehicleSoulsContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Entities and Components

### LSArenaSoundComponent.LSEquipmentPanelSounds._isAbilityReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Entities and Components

### LSArenaSoundComponent.LSEquipmentPanelSounds._isEmptySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Entities and Components

### LSArenaSoundComponent.LSEquipmentPanelSounds._isLSEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Entities and Components

### LSArenaSoundComponent.LSEquipmentPanelSounds._isPlayerAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Entities and Components

### LSArenaSoundComponent.LSEquipmentPanelSounds._onEquipmentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Entities and Components

### LSArenaSoundComponent.LSEquipmentPanelSounds._onHandleEquipmentPressed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Entities and Components

### LSArenaSoundComponent.LSEquipmentPanelSounds._onSoulsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newCount, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Entities and Components

### LSArenaSoundComponent.LSEquipmentPanelSounds._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Entities and Components

### LSArenaSoundComponent.LSEquipmentPanelSounds._play

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Entities and Components

### LSArenaSoundComponent.LSEquipmentPanelSounds._playOnNextTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Entities and Components

### LSArenaSoundComponent.LSEquipmentPanelSounds._updateAbilities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Entities and Components

### LSArenaSoundComponent.LSEquipmentPanelSounds.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Logic

### LSArenaSoundComponent.LSEquipmentPanelSounds.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Damage and Destruction

### LSArenaSoundComponent.LSEquipmentPanelSounds.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Logic, Entities and Components

### LSArenaSoundComponent.LSPersonalDeathZoneSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_onPlayerEnteredDeathZone", 
    "_onPlayerLeftDeathZone", 
    "_personalDeathZonesCtrl", 
    "onAvatarReady", 
    "onDestroy", 
    "sessionProvider"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSPersonalDeathZoneSounds._onPlayerEnteredDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSPersonalDeathZoneSounds"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSPersonalDeathZoneSounds._onPlayerLeftDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSPersonalDeathZoneSounds"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSPersonalDeathZoneSounds._personalDeathZonesCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.LSPersonalDeathZoneSounds"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSPersonalDeathZoneSounds.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSPersonalDeathZoneSounds"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSPersonalDeathZoneSounds.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSPersonalDeathZoneSounds"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.LSPostMortemSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_onPostMortemSwitched", 
    "_onVehicleRespawned", 
    "onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSPostMortemSounds._onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSPostMortemSounds"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSPostMortemSounds._onVehicleRespawned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSPostMortemSounds"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSPostMortemSounds.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSPostMortemSounds"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSPostMortemSounds.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSPostMortemSounds"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.LSStaticDeathZoneSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_onVehicleReceiveDamageByDeathZone", 
    "_onVehicleStateUpdated", 
    "onAvatarReady", 
    "onDestroy", 
    "sessionProvider"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSStaticDeathZoneSounds._onVehicleReceiveDamageByDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneId, vehicleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSStaticDeathZoneSounds"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.LSStaticDeathZoneSounds._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, deathZoneState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSStaticDeathZoneSounds"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSStaticDeathZoneSounds.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSStaticDeathZoneSounds"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSStaticDeathZoneSounds.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSStaticDeathZoneSounds"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.LSTeamFightVoiceovers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getAlliesAliveCount", 
    "_onArenaVehicleKilled", 
    "arenaDP", 
    "onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSTeamFightVoiceovers._getAlliesAliveCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSTeamFightVoiceovers"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSTeamFightVoiceovers._onArenaVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSTeamFightVoiceovers"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSTeamFightVoiceovers.arenaDP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.LSTeamFightVoiceovers"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSTeamFightVoiceovers.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSTeamFightVoiceovers"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSTeamFightVoiceovers.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSTeamFightVoiceovers"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.LSVoiceovers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_onArenaPeriodChaned", 
    "_onEnemiesInfoChanged", 
    "onAvatarReady", 
    "onDestroy", 
    "onPhaseChanged", 
    "oneMinuteLeft"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSVoiceovers._onArenaPeriodChaned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSVoiceovers"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSVoiceovers._onEnemiesInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSVoiceovers"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSVoiceovers.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSVoiceovers"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSVoiceovers.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSVoiceovers"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent.LSVoiceovers.onPhaseChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activePhase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSVoiceovers"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.LSVoiceovers.oneMinuteLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lastPhase, isInDelta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaSoundComponent.LSVoiceovers"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent._LS_MODE_WORLD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### LSArenaSoundComponent._PHASE_END_WARNING_TIME_OFFSET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

62

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent._PHASE_END_WARNING_TIME_OFFSET_DELTA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSArenaSoundComponent.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### LSArenaSoundComponent.playSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- LSArenaSoundComponent.LSVoiceovers - **INHERITS** -> last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent.LSVoiceovers - **DECLARES_METHOD** -> LSArenaSoundComponent.LSVoiceovers.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSVoiceovers - **DECLARES_METHOD** -> LSArenaSoundComponent.LSVoiceovers.onPhaseChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSVoiceovers - **DECLARES_METHOD** -> LSArenaSoundComponent.LSVoiceovers.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSVoiceovers - **DECLARES_METHOD** -> LSArenaSoundComponent.LSVoiceovers._onArenaPeriodChaned (Runtime class dictionary)
- LSArenaSoundComponent.LSVoiceovers - **DECLARES_METHOD** -> LSArenaSoundComponent.LSVoiceovers.oneMinuteLeft (Runtime class dictionary)
- LSArenaSoundComponent.LSVoiceovers - **DECLARES_METHOD** -> LSArenaSoundComponent.LSVoiceovers._onEnemiesInfoChanged (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSArenaSoundComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSArenaSoundComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSArenaSoundComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.start (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSArenaSoundComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSArenaSoundComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSArenaSoundComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSArenaSoundComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- LSArenaSoundComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSArenaSoundComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSArenaSoundComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSArenaSoundComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSArenaSoundComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSArenaSoundComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSArenaSoundComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSArenaSoundComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSArenaSoundComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSArenaSoundComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSArenaSoundComponent.LSArenaPhasesComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSArenaSoundComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.LSArenaPhasesComponent.cleanBCMarkers (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.LSArenaPhasesComponent.onPhaseTimeChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.LSArenaPhasesComponent.set_activeEnvironment (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.LSArenaPhasesComponent.onCleanBCMarkersRequested (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.LSArenaPhasesComponent.onHideVehicleOnMinimap (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.LSArenaPhasesComponent._onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.LSArenaPhasesComponent.onPhaseChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.LSArenaPhasesComponent._setupEnvironment (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.LSArenaPhasesComponent.set_activePhase (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.LSArenaPhasesComponent.getInstance (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.LSArenaPhasesComponent.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.LSArenaPhasesComponent._onBattleLoading (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.LSArenaPhasesComponent.set_timeLeft (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.LSArenaPhasesComponent.hideVehicleOnMinimap (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.LSArenaPhasesComponent.isLastPhase (Runtime class dictionary)
- LSArenaSoundComponent - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- LSArenaSoundComponent.LSEquipmentPanelSounds - **INHERITS** -> last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent.LSEquipmentPanelSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSEquipmentPanelSounds._checkEquipmentState (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSEquipmentPanelSounds._isLSEquipment (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSEquipmentPanelSounds._isEmptySlot (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSEquipmentPanelSounds._getPlayerVehicleSoulsContainer (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSEquipmentPanelSounds._isPlayerAlive (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSEquipmentPanelSounds._updateAbilities (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSEquipmentPanelSounds._play (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSEquipmentPanelSounds._onHandleEquipmentPressed (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSEquipmentPanelSounds._onEquipmentUpdated (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSEquipmentPanelSounds.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSEquipmentPanelSounds._onVehicleStateUpdated (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSEquipmentPanelSounds._clearCB (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSEquipmentPanelSounds.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSEquipmentPanelSounds._onSoulsChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds - **DECLARES_PROPERTY** -> LSArenaSoundComponent.LSEquipmentPanelSounds.vehicle (Runtime property descriptor)
- LSArenaSoundComponent.LSEquipmentPanelSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSEquipmentPanelSounds._playOnNextTick (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSEquipmentPanelSounds._isAbilityReady (Runtime class dictionary)
- LSArenaSoundComponent.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- LSArenaSoundComponent.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- LSArenaSoundComponent.ComponentsHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSArenaSoundComponent.ComponentsHolder - **DECLARES_METHOD** -> LSArenaSoundComponent.ComponentsHolder.addComponents (Runtime class dictionary)
- LSArenaSoundComponent.ComponentsHolder - **DECLARES_METHOD** -> LSArenaSoundComponent.ComponentsHolder.call (Runtime class dictionary)
- LSArenaSoundComponent.ComponentsHolder - **DECLARES_METHOD** -> LSArenaSoundComponent.ComponentsHolder.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.ComponentsHolder - **DECLARES_METHOD** -> LSArenaSoundComponent.ComponentsHolder.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSTeamFightVoiceovers - **INHERITS** -> last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent.LSTeamFightVoiceovers - **DECLARES_METHOD** -> LSArenaSoundComponent.LSTeamFightVoiceovers._getAlliesAliveCount (Runtime class dictionary)
- LSArenaSoundComponent.LSTeamFightVoiceovers - **DECLARES_PROPERTY** -> LSArenaSoundComponent.LSTeamFightVoiceovers.arenaDP (Runtime property descriptor)
- LSArenaSoundComponent.LSTeamFightVoiceovers - **DECLARES_METHOD** -> LSArenaSoundComponent.LSTeamFightVoiceovers.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSTeamFightVoiceovers - **DECLARES_METHOD** -> LSArenaSoundComponent.LSTeamFightVoiceovers.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSTeamFightVoiceovers - **DECLARES_METHOD** -> LSArenaSoundComponent.LSTeamFightVoiceovers._onArenaVehicleKilled (Runtime class dictionary)
- LSArenaSoundComponent - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- LSArenaSoundComponent.LSPostMortemSounds - **INHERITS** -> last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent.LSPostMortemSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSPostMortemSounds._onPostMortemSwitched (Runtime class dictionary)
- LSArenaSoundComponent.LSPostMortemSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSPostMortemSounds.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSPostMortemSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSPostMortemSounds.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSPostMortemSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSPostMortemSounds._onVehicleRespawned (Runtime class dictionary)
- LSArenaSoundComponent - **IMPORTS** -> WWISE (Runtime module namespace reference)
- LSArenaSoundComponent.LSBattleMusic - **INHERITS** -> last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent.LSBattleMusic - **DECLARES_METHOD** -> LSArenaSoundComponent.LSBattleMusic.onPhaseChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSBattleMusic - **DECLARES_METHOD** -> LSArenaSoundComponent.LSBattleMusic.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSBattleMusic - **DECLARES_METHOD** -> LSArenaSoundComponent.LSBattleMusic._onEnemiesInfoChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSBattleMusic - **DECLARES_METHOD** -> LSArenaSoundComponent.LSBattleMusic._playMusic (Runtime class dictionary)
- LSArenaSoundComponent.LSBattleMusic - **DECLARES_METHOD** -> LSArenaSoundComponent.LSBattleMusic.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSBattleMusic - **DECLARES_METHOD** -> LSArenaSoundComponent.LSBattleMusic._changeMusicByEnemiesInfo (Runtime class dictionary)
- LSArenaSoundComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- LSArenaSoundComponent.LSArenaSoundComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSArenaSoundComponent.LSArenaSoundComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.LSArenaSoundComponent._onPhaseChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaSoundComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.LSArenaSoundComponent.onBotCreated (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaSoundComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.LSArenaSoundComponent._onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaSoundComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.LSArenaSoundComponent._onArenaPeriodChaned (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaSoundComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.LSArenaSoundComponent.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaSoundComponent - **DECLARES_PROPERTY** -> LSArenaSoundComponent.LSArenaSoundComponent.lsBattleGuiCtrl (Runtime property descriptor)
- LSArenaSoundComponent.LSArenaSoundComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.LSArenaSoundComponent._setPhaseStates (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaSoundComponent - **DECLARES_METHOD** -> LSArenaSoundComponent.LSArenaSoundComponent._onPhaseTimeChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSPersonalDeathZoneSounds - **INHERITS** -> last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent.LSPersonalDeathZoneSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSPersonalDeathZoneSounds.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSPersonalDeathZoneSounds - **DECLARES_PROPERTY** -> LSArenaSoundComponent.LSPersonalDeathZoneSounds._personalDeathZonesCtrl (Runtime property descriptor)
- LSArenaSoundComponent.LSPersonalDeathZoneSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSPersonalDeathZoneSounds._onPlayerEnteredDeathZone (Runtime class dictionary)
- LSArenaSoundComponent.LSPersonalDeathZoneSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSPersonalDeathZoneSounds._onPlayerLeftDeathZone (Runtime class dictionary)
- LSArenaSoundComponent.LSPersonalDeathZoneSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSPersonalDeathZoneSounds.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSStaticDeathZoneSounds - **INHERITS** -> last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent.LSStaticDeathZoneSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSStaticDeathZoneSounds._onVehicleStateUpdated (Runtime class dictionary)
- LSArenaSoundComponent.LSStaticDeathZoneSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSStaticDeathZoneSounds.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSStaticDeathZoneSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSStaticDeathZoneSounds.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSStaticDeathZoneSounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSStaticDeathZoneSounds._onVehicleReceiveDamageByDeathZone (Runtime class dictionary)
- LSArenaSoundComponent.DifficultyState - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- LSArenaSoundComponent.DifficultyState - **DECLARES_METHOD** -> LSArenaSoundComponent.DifficultyState.VALUE (Runtime class dictionary)
- LSArenaSoundComponent.LSConvoySounds - **INHERITS** -> last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent.LSConvoySounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSConvoySounds.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSConvoySounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSConvoySounds._onConvoyStatusChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSConvoySounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSConvoySounds.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSConvoySounds - **DECLARES_METHOD** -> LSArenaSoundComponent.LSConvoySounds._onConvoyDistanceIndicatorChanged (Runtime class dictionary)
- LSArenaSoundComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)