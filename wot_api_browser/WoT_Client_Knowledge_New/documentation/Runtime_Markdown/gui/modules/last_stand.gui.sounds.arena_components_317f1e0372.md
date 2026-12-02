# last_stand.gui.sounds.arena_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.sounds.arena_components
- **Objects:** 179
- **Updated:** 2026-12-02 11:21:37

## Objects

### last_stand.gui.sounds.arena_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/sounds/arena_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BATTLE_CTRL_ID", 
    "BattleEquipmentPanelSounds", 
    "BattleMusic", 
    "BigWorld", 
    "CONVOY_PROGRESS_RTPC", 
    "DeathZoneSounds", 
    "EQUIPMENT_STAGES", 
    "IBattleSessionProvider", 
    "INVALID_PHASE", 
    "LSArenaPhasesComponent", 
    "LSBattleMusic", 
    "LSConvoySounds", 
    "LSEquipmentPanelSounds", 
    "LSPersonalDeathZoneSounds", 
    "LSPostMortemSounds", 
    "LSStaticDeathZoneSounds", 
    "LSTeamFightVoiceovers", 
    "LSVoiceovers", 
    "LastStandVO", 
    "PLAYERS_TEAM", 
    "PersonalDeathZoneAbilityBossState", 
    "PersonalDeathZoneSounds", 
    "PostMortemSounds", 
    "SoundComponentBase", 
    "StaticDeathZone", 
    "VEHICLE_VIEW_STATE", 
    "VehicleRespawnComponent", 
    "WWISE", 
    "_LS_EMPTY_SLOT", 
    "_LS_EQUIPMENT", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "playSound", 
    "playVoiceover"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.ARENA_PERIOD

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

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.BattleEquipmentPanelSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ACTIVATE", 
    "NOT_READY", 
    "READY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.arena_components.BattleMusic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BOTS_DESTROYED", 
    "WAVE_STARTED", 
    "WIN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.CONVOY_PROGRESS_RTPC

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

RTPC_ext_ls_boss_bomber

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.DeathZoneSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "DAMAGE", 
    "ENTER", 
    "LEAVE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.EQUIPMENT_STAGES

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

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, Entities and Components

### last_stand.gui.sounds.arena_components.EQUIPMENT_STAGES.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.EQUIPMENT_STAGES"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, Entities and Components

### last_stand.gui.sounds.arena_components.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Damage and Destruction, Entities and Components

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Client-Server Communication, Entities and Components

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Damage and Destruction, Entities and Components

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Sound and Audio, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Visual Effects, Entities and Components

### last_stand.gui.sounds.arena_components.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Ballistics and Shells, Entities and Components

### last_stand.gui.sounds.arena_components.INVALID_PHASE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent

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

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent"
}

**Additional Topics:** Entities and Components, Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent._onBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent._setupEnvironment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.cleanBCMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.getInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.hideVehicleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.isLastPhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.onCleanBCMarkersRequested

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Entities and Components

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Entities and Components

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.onHideVehicleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.onPhaseChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.onPhaseTimeChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.set_activeEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.set_activePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.set_timeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSArenaPhasesComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSBattleMusic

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

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSBattleMusic._changeMusicByEnemiesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSBattleMusic"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSBattleMusic._onEnemiesInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSBattleMusic"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSBattleMusic._playMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSBattleMusic"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSBattleMusic.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSBattleMusic"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSBattleMusic.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSBattleMusic"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Entities and Components

### last_stand.gui.sounds.arena_components.LSBattleMusic.onPhaseChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSBattleMusic"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSConvoySounds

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

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSConvoySounds._onConvoyDistanceIndicatorChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSConvoySounds"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSConvoySounds._onConvoyStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSConvoySounds"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSConvoySounds.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSConvoySounds"
}

**Additional Topics:** Entities and Components, Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSConvoySounds.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSConvoySounds"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Entities and Components

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds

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

**Additional Topics:** Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._checkEquipmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._clearCB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._getPlayerVehicleSoulsContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._isAbilityReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._isEmptySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._isLSEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._isPlayerAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._onEquipmentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._onHandleEquipmentPressed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._onSoulsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newCount, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._play

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._playOnNextTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._updateAbilities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds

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

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds._onPlayerEnteredDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds._onPlayerLeftDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds._personalDeathZonesCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds"
}

**Additional Topics:** Entities and Components, Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Entities and Components

### last_stand.gui.sounds.arena_components.LSPostMortemSounds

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

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSPostMortemSounds._onPostMortemSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noRespawnPossible, respawnAvailable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSPostMortemSounds"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSPostMortemSounds._onVehicleRespawned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSPostMortemSounds"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSPostMortemSounds.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSPostMortemSounds"
}

**Additional Topics:** Entities and Components, Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSPostMortemSounds.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSPostMortemSounds"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Entities and Components

### last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds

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

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds._onVehicleReceiveDamageByDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneId, vehicleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Entities and Components

### last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, deathZoneState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds"
}

**Additional Topics:** Entities and Components, Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Entities and Components

### last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers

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

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers._getAlliesAliveCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers._onArenaVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers.arenaDP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers"
}

**Additional Topics:** Sound and Audio, Entities and Components, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Entities and Components

### last_stand.gui.sounds.arena_components.LSVoiceovers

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

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSVoiceovers._onArenaPeriodChaned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSVoiceovers"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSVoiceovers._onEnemiesInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSVoiceovers"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSVoiceovers.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSVoiceovers"
}

**Additional Topics:** Sound and Audio, Entities and Components, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSVoiceovers.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSVoiceovers"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Entities and Components

### last_stand.gui.sounds.arena_components.LSVoiceovers.onPhaseChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activePhase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSVoiceovers"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LSVoiceovers.oneMinuteLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lastPhase, isInDelta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LSVoiceovers"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LastStandVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ALLY_1_TANKS_LEFT", 
    "ALLY_2_TANKS_LEFT", 
    "ALLY_3_TANKS_LEFT", 
    "ALLY_4_TANKS_LEFT", 
    "BATTLE_STARTED", 
    "LOSE", 
    "ONE_MINUTE_LEFT", 
    "PLAYER_DEAD", 
    "WAVE_2_STARTED", 
    "WAVE_3_STARTED", 
    "WAVE_4_STARTED", 
    "WAVE_5_STARTED", 
    "WAVE_FINISHED", 
    "WIN", 
    "getAllyTanksLeftVO", 
    "getWaveStartedVO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LastStandVO.getAllyTanksLeftVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, alliesAliveCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LastStandVO"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.LastStandVO.getWaveStartedVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, phase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.LastStandVO"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.PLAYERS_TEAM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.PersonalDeathZoneAbilityBossState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ENTER", 
    "EXIT", 
    "GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.PersonalDeathZoneSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ACTIVATION", 
    "DEACTIVATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.PostMortemSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "OFF", 
    "ON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.SoundComponentBase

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

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.SoundComponentBase.arenaPhases

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.SoundComponentBase"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.SoundComponentBase.clearAndDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.SoundComponentBase"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Entities and Components

### last_stand.gui.sounds.arena_components.SoundComponentBase.lsBattleGuiCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.SoundComponentBase"
}

**Additional Topics:** Battle Logic, Sound and Audio, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.SoundComponentBase.onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.SoundComponentBase"
}

**Additional Topics:** Entities and Components, Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.arena_components.SoundComponentBase.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.SoundComponentBase"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Entities and Components

### last_stand.gui.sounds.arena_components.SoundComponentBase.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.SoundComponentBase"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.StaticDeathZone

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_StaticDeathZone__setCallbackOnLeaveDeathZone", 
    "_createMarker", 
    "_getVehicleUnderFire", 
    "_onAvatarReady", 
    "_onAvatarVehicleChanged", 
    "_onLeaveDeathZone", 
    "_playDamageEffect", 
    "_removeMarker", 
    "_updateVehicleUnderFire", 
    "getClosestPoint", 
    "isAvatarReady", 
    "masks", 
    "onActiveChanged", 
    "onDamage", 
    "onDeathZoneDamage", 
    "onDeathZoneNotification", 
    "onDynamicComponentCreated", 
    "onEnterWorld", 
    "onEntityEnteredInZone", 
    "onEntityLeftZone", 
    "onLeaveWorld", 
    "onVehicleEntered", 
    "onVehicleLeft", 
    "sessionProvider", 
    "set_isActive", 
    "visual"
  ], 
  "bases": [
    "LimitedVisibilityEntity.LimitedVisibilityEntity"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.StaticDeathZone._StaticDeathZone__setCallbackOnLeaveDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Entities and Components

### last_stand.gui.sounds.arena_components.StaticDeathZone._createMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.StaticDeathZone._getVehicleUnderFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.StaticDeathZone._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Entities and Components, Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.arena_components.StaticDeathZone._onAvatarVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Entities and Components, Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.arena_components.StaticDeathZone._onLeaveDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.StaticDeathZone._playDamageEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId, vfx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Visual Effects

### last_stand.gui.sounds.arena_components.StaticDeathZone._removeMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.StaticDeathZone._updateVehicleUnderFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.StaticDeathZone.getClosestPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos, searchRadius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.StaticDeathZone.isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Entities and Components, Sound and Audio, Battle Logic, Equipment and Consumables

### last_stand.gui.sounds.arena_components.StaticDeathZone.masks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.StaticDeathZone.onActiveChanged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.StaticDeathZone.onDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Entities and Components

### last_stand.gui.sounds.arena_components.StaticDeathZone.onDeathZoneDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId, vfx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Entities and Components

### last_stand.gui.sounds.arena_components.StaticDeathZone.onDeathZoneNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show, entityID, timeToStrike, waveDuration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.StaticDeathZone.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.StaticDeathZone.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.StaticDeathZone.onEntityEnteredInZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Entities and Components, Sound and Audio, Battle Logic, BigWorld Engine

### last_stand.gui.sounds.arena_components.StaticDeathZone.onEntityLeftZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Entities and Components, Sound and Audio, Battle Logic, BigWorld Engine

### last_stand.gui.sounds.arena_components.StaticDeathZone.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.StaticDeathZone.onVehicleEntered

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.StaticDeathZone.onVehicleLeft

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.StaticDeathZone.set_isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.StaticDeathZone.visual

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.arena_components.StaticDeathZone"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.VEHICLE_VIEW_STATE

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

### last_stand.gui.sounds.arena_components.VehicleRespawnComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_explodeVehicleBeforeRespawn", 
    "_onVehicleAppeared", 
    "_respawnVehicle", 
    "chooseSpawnGroup", 
    "guiSessionProvider", 
    "onDestroy", 
    "onSetSpawnTime", 
    "onVehicleRespawned", 
    "set_respawnState", 
    "set_spawnTime", 
    "waitForRespawnReadiness"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.VehicleRespawnComponent._explodeVehicleBeforeRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.VehicleRespawnComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.VehicleRespawnComponent._onVehicleAppeared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.VehicleRespawnComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.VehicleRespawnComponent._respawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.VehicleRespawnComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.VehicleRespawnComponent.chooseSpawnGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.VehicleRespawnComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.VehicleRespawnComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.VehicleRespawnComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Entities and Components

### last_stand.gui.sounds.arena_components.VehicleRespawnComponent.onSetSpawnTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.VehicleRespawnComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.VehicleRespawnComponent.onVehicleRespawned

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.VehicleRespawnComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.VehicleRespawnComponent.set_respawnState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.VehicleRespawnComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.VehicleRespawnComponent.set_spawnTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.VehicleRespawnComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.VehicleRespawnComponent.waitForRespawnReadiness

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.sounds.arena_components.VehicleRespawnComponent"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components._LS_EMPTY_SLOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

LS_emptySlot

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components._LS_EQUIPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

LS_equipment

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, Entities and Components

### last_stand.gui.sounds.arena_components.g_playerEvents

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

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.playSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### last_stand.gui.sounds.arena_components.playVoiceover

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (voiceover)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

## Relationships

- last_stand.gui.sounds.arena_components.LSVoiceovers - **INHERITS** -> last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.LSVoiceovers - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSVoiceovers.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSVoiceovers - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSVoiceovers.onPhaseChanged (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSVoiceovers - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSVoiceovers.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSVoiceovers - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSVoiceovers._onArenaPeriodChaned (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSVoiceovers - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSVoiceovers.oneMinuteLeft (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSVoiceovers - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSVoiceovers._onEnemiesInfoChanged (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.EQUIPMENT_STAGES - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **INHERITS** -> LimitedVisibilityEntity.LimitedVisibilityEntity (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.StaticDeathZone.onVehicleEntered (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.StaticDeathZone.onVehicleLeft (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.StaticDeathZone._playDamageEffect (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_PROPERTY** -> last_stand.gui.sounds.arena_components.StaticDeathZone.masks (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.StaticDeathZone.onDeathZoneDamage (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.StaticDeathZone._removeMarker (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.StaticDeathZone.set_isActive (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_PROPERTY** -> last_stand.gui.sounds.arena_components.StaticDeathZone.visual (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.StaticDeathZone.onDamage (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.StaticDeathZone.onDeathZoneNotification (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.StaticDeathZone.onLeaveWorld (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.StaticDeathZone._getVehicleUnderFire (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.StaticDeathZone._createMarker (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_PROPERTY** -> last_stand.gui.sounds.arena_components.StaticDeathZone.onActiveChanged (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.StaticDeathZone._updateVehicleUnderFire (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.StaticDeathZone._onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.StaticDeathZone.onEnterWorld (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.StaticDeathZone.onEntityLeftZone (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.StaticDeathZone.onDynamicComponentCreated (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.StaticDeathZone.getClosestPoint (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.StaticDeathZone._StaticDeathZone__setCallbackOnLeaveDeathZone (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.StaticDeathZone._onAvatarVehicleChanged (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_PROPERTY** -> last_stand.gui.sounds.arena_components.StaticDeathZone.isAvatarReady (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.StaticDeathZone.onEntityEnteredInZone (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.StaticDeathZone - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.StaticDeathZone._onLeaveDeathZone (Runtime class dictionary)
- last_stand.gui.sounds.arena_components - **IMPORTS** -> WWISE (Runtime module namespace reference)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.cleanBCMarkers (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.onPhaseTimeChanged (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.set_activeEnvironment (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.onCleanBCMarkersRequested (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.onHideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSArenaPhasesComponent._onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.onPhaseChanged (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSArenaPhasesComponent._setupEnvironment (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.set_activePhase (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.getInstance (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSArenaPhasesComponent._onBattleLoading (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.set_timeLeft (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.hideVehicleOnMinimap (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSArenaPhasesComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSArenaPhasesComponent.isLastPhase (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.BattleEquipmentPanelSounds - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.BattleMusic - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.arena_components - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds - **INHERITS** -> last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._checkEquipmentState (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._isLSEquipment (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._isEmptySlot (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._getPlayerVehicleSoulsContainer (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._isPlayerAlive (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._updateAbilities (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._play (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._onHandleEquipmentPressed (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._onEquipmentUpdated (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._onVehicleStateUpdated (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._clearCB (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._onSoulsChanged (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds - **DECLARES_PROPERTY** -> last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds.vehicle (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._playOnNextTick (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSEquipmentPanelSounds._isAbilityReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers - **INHERITS** -> last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers._getAlliesAliveCount (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers - **DECLARES_PROPERTY** -> last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers.arenaDP (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSTeamFightVoiceovers._onArenaVehicleKilled (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.SoundComponentBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.SoundComponentBase - **DECLARES_PROPERTY** -> last_stand.gui.sounds.arena_components.SoundComponentBase.parent (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.SoundComponentBase - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.SoundComponentBase.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.SoundComponentBase - **DECLARES_PROPERTY** -> last_stand.gui.sounds.arena_components.SoundComponentBase.arenaPhases (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.SoundComponentBase - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.SoundComponentBase.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.SoundComponentBase - **DECLARES_PROPERTY** -> last_stand.gui.sounds.arena_components.SoundComponentBase.lsBattleGuiCtrl (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.SoundComponentBase - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.SoundComponentBase.clearAndDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.PersonalDeathZoneAbilityBossState - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.LSBattleMusic - **INHERITS** -> last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.LSBattleMusic - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSBattleMusic.onPhaseChanged (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSBattleMusic - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSBattleMusic.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSBattleMusic - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSBattleMusic._onEnemiesInfoChanged (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSBattleMusic - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSBattleMusic._playMusic (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSBattleMusic - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSBattleMusic.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSBattleMusic - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSBattleMusic._changeMusicByEnemiesInfo (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.VehicleRespawnComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.VehicleRespawnComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.VehicleRespawnComponent._explodeVehicleBeforeRespawn (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.VehicleRespawnComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.VehicleRespawnComponent.set_respawnState (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.VehicleRespawnComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.VehicleRespawnComponent.waitForRespawnReadiness (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.VehicleRespawnComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.VehicleRespawnComponent.chooseSpawnGroup (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.VehicleRespawnComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.VehicleRespawnComponent._respawnVehicle (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.VehicleRespawnComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.VehicleRespawnComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.VehicleRespawnComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.VehicleRespawnComponent.onSetSpawnTime (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.VehicleRespawnComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.VehicleRespawnComponent._onVehicleAppeared (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.VehicleRespawnComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.VehicleRespawnComponent.onVehicleRespawned (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.VehicleRespawnComponent - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.VehicleRespawnComponent.set_spawnTime (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.PostMortemSounds - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.arena_components - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds - **INHERITS** -> last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds._onVehicleStateUpdated (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSStaticDeathZoneSounds._onVehicleReceiveDamageByDeathZone (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.DeathZoneSounds - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds - **INHERITS** -> last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds - **DECLARES_PROPERTY** -> last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds._personalDeathZonesCtrl (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds._onPlayerEnteredDeathZone (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds._onPlayerLeftDeathZone (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSPersonalDeathZoneSounds.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LastStandVO - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.LastStandVO - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LastStandVO.getAllyTanksLeftVO (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LastStandVO - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LastStandVO.getWaveStartedVO (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.PersonalDeathZoneSounds - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSPostMortemSounds - **INHERITS** -> last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.LSPostMortemSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSPostMortemSounds._onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSPostMortemSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSPostMortemSounds.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSPostMortemSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSPostMortemSounds.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSPostMortemSounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSPostMortemSounds._onVehicleRespawned (Runtime class dictionary)
- last_stand.gui.sounds.arena_components - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- last_stand.gui.sounds.arena_components.LSConvoySounds - **INHERITS** -> last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- last_stand.gui.sounds.arena_components.LSConvoySounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSConvoySounds.onAvatarReady (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSConvoySounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSConvoySounds._onConvoyStatusChanged (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSConvoySounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSConvoySounds.onDestroy (Runtime class dictionary)
- last_stand.gui.sounds.arena_components.LSConvoySounds - **DECLARES_METHOD** -> last_stand.gui.sounds.arena_components.LSConvoySounds._onConvoyDistanceIndicatorChanged (Runtime class dictionary)