# PersonalDeathZone

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/PersonalDeathZone
- **Objects:** 68
- **Updated:** 2026-12-02 10:57:01

## Objects

### PersonalDeathZone

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/PersonalDeathZone.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AreaOfEffect", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "IBattleSessionProvider", 
    "Math", 
    "PersonalDeathZone", 
    "TRIGGER_NAME_PREFIX", 
    "TriggersManager", 
    "absolute_import", 
    "dependency", 
    "round_py2_style"
  ]
}

**Additional Topics:** Maps and Environment

### PersonalDeathZone.AreaOfEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "MAX_LAG", 
    "_AreaOfEffect__destroyAreaGO", 
    "_AreaOfEffect__onAreaGOLoaded", 
    "_AreaOfEffect__onSettingsChanged", 
    "_AreaOfEffect__settingsCore", 
    "_adjustedDelay", 
    "_areaDestroy", 
    "_direction", 
    "_isAreaVisible", 
    "_isAttackerEnemy", 
    "_isMarkersManagerReady", 
    "_onMarkersCreated", 
    "_showArea", 
    "_showMarker", 
    "areaColor", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "sessionProvider"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "AreaOfEffect.EffectRunner"
  ]
}

**Additional Topics:** Visual Effects, Maps and Environment

### PersonalDeathZone.AreaOfEffect._AreaOfEffect__destroyAreaGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.AreaOfEffect"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Maps and Environment

### PersonalDeathZone.AreaOfEffect._AreaOfEffect__onAreaGOLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Maps and Environment

### PersonalDeathZone.AreaOfEffect._AreaOfEffect__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Maps and Environment, Resources and Configuration, XML and Game Configuration

### PersonalDeathZone.AreaOfEffect._adjustedDelay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Maps and Environment, Timers and Scheduling

### PersonalDeathZone.AreaOfEffect._areaDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.AreaOfEffect"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Maps and Environment

### PersonalDeathZone.AreaOfEffect._direction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Maps and Environment

### PersonalDeathZone.AreaOfEffect._isAreaVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Maps and Environment

### PersonalDeathZone.AreaOfEffect._isAttackerEnemy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Maps and Environment

### PersonalDeathZone.AreaOfEffect._isMarkersManagerReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Battle Interface and HUD, Maps and Environment

### PersonalDeathZone.AreaOfEffect._onMarkersCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Battle Interface and HUD, Maps and Environment

### PersonalDeathZone.AreaOfEffect._showArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Maps and Environment

### PersonalDeathZone.AreaOfEffect._showMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Battle Interface and HUD, Maps and Environment

### PersonalDeathZone.AreaOfEffect.areaColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Maps and Environment

### PersonalDeathZone.AreaOfEffect.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Maps and Environment

### PersonalDeathZone.AreaOfEffect.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.AreaOfEffect"
}

**Additional Topics:** Visual Effects, Maps and Environment

### PersonalDeathZone.BATTLE_CTRL_ID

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

**Additional Topics:** Battle Logic, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Social Features and Communication

### PersonalDeathZone.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Maps and Environment, Social Features and Communication

### PersonalDeathZone.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Security and Validation, Vehicles

### PersonalDeathZone.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Replays and Battle Recording

### PersonalDeathZone.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Maps and Environment, Missions and Objectives

### PersonalDeathZone.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Vehicles

### PersonalDeathZone.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Maps and Environment, Vehicles

### PersonalDeathZone.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Vehicles

### PersonalDeathZone.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Vehicles

### PersonalDeathZone.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Vehicles

### PersonalDeathZone.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Maps and Environment

### PersonalDeathZone.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Vehicles

### PersonalDeathZone.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Maps and Environment, Vehicles

### PersonalDeathZone.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Maps and Environment, Vehicles

### PersonalDeathZone.PersonalDeathZone

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_TRIGGER_DIRECTION_AXIS", 
    "_TRIGGER_EXIT_INTERVAL", 
    "_TRIGGER_NAME_TEMPLATE", 
    "_TRIGGER_SCALE", 
    "_TRIGGER_TYPE", 
    "_guiController", 
    "_guiSessionProvider", 
    "_hideMarker", 
    "_isOwnTrigger", 
    "_onVehicleKilled", 
    "_showMarker", 
    "adjustedDelay", 
    "delay", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onTriggerActivated", 
    "onTriggerDeactivated"
  ], 
  "bases": [
    "AreaOfEffect.AreaOfEffect", 
    "TriggersManager.ITriggerListener"
  ]
}

**Additional Topics:** Maps and Environment

### PersonalDeathZone.PersonalDeathZone._guiController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.PersonalDeathZone"
}

**Additional Topics:** Entities and Components, Maps and Environment

### PersonalDeathZone.PersonalDeathZone._hideMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.PersonalDeathZone"
}

**Additional Topics:** Battle Interface and HUD, Maps and Environment

### PersonalDeathZone.PersonalDeathZone._isOwnTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.PersonalDeathZone"
}

**Additional Topics:** Maps and Environment

### PersonalDeathZone.PersonalDeathZone._onVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, victimID, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.PersonalDeathZone"
}

**Additional Topics:** Maps and Environment, Vehicles

### PersonalDeathZone.PersonalDeathZone._showMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.PersonalDeathZone"
}

**Additional Topics:** Battle Interface and HUD, Maps and Environment

### PersonalDeathZone.PersonalDeathZone.adjustedDelay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.PersonalDeathZone"
}

**Additional Topics:** Maps and Environment, Timers and Scheduling

### PersonalDeathZone.PersonalDeathZone.delay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PersonalDeathZone.PersonalDeathZone"
}

**Additional Topics:** Maps and Environment, Timers and Scheduling

### PersonalDeathZone.PersonalDeathZone.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.PersonalDeathZone"
}

**Additional Topics:** Maps and Environment

### PersonalDeathZone.PersonalDeathZone.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.PersonalDeathZone"
}

**Additional Topics:** Maps and Environment

### PersonalDeathZone.PersonalDeathZone.onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.PersonalDeathZone"
}

**Additional Topics:** Maps and Environment

### PersonalDeathZone.PersonalDeathZone.onTriggerDeactivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PersonalDeathZone.PersonalDeathZone"
}

**Additional Topics:** Maps and Environment

### PersonalDeathZone.TRIGGER_NAME_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

personal_deathzone

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Maps and Environment

### PersonalDeathZone.round_py2_style

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Maps and Environment

## Relationships

- PersonalDeathZone.AreaOfEffect - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- PersonalDeathZone.AreaOfEffect - **INHERITS** -> AreaOfEffect.EffectRunner (Runtime class __bases__)
- PersonalDeathZone.AreaOfEffect - **DECLARES_METHOD** -> PersonalDeathZone.AreaOfEffect._isAreaVisible (Runtime class dictionary)
- PersonalDeathZone.AreaOfEffect - **DECLARES_METHOD** -> PersonalDeathZone.AreaOfEffect._onMarkersCreated (Runtime class dictionary)
- PersonalDeathZone.AreaOfEffect - **DECLARES_PROPERTY** -> PersonalDeathZone.AreaOfEffect._adjustedDelay (Runtime property descriptor)
- PersonalDeathZone.AreaOfEffect - **DECLARES_METHOD** -> PersonalDeathZone.AreaOfEffect._AreaOfEffect__onSettingsChanged (Runtime class dictionary)
- PersonalDeathZone.AreaOfEffect - **DECLARES_METHOD** -> PersonalDeathZone.AreaOfEffect._areaDestroy (Runtime class dictionary)
- PersonalDeathZone.AreaOfEffect - **DECLARES_PROPERTY** -> PersonalDeathZone.AreaOfEffect._direction (Runtime property descriptor)
- PersonalDeathZone.AreaOfEffect - **DECLARES_METHOD** -> PersonalDeathZone.AreaOfEffect._showArea (Runtime class dictionary)
- PersonalDeathZone.AreaOfEffect - **DECLARES_METHOD** -> PersonalDeathZone.AreaOfEffect.onEnterWorld (Runtime class dictionary)
- PersonalDeathZone.AreaOfEffect - **DECLARES_PROPERTY** -> PersonalDeathZone.AreaOfEffect.areaColor (Runtime property descriptor)
- PersonalDeathZone.AreaOfEffect - **DECLARES_METHOD** -> PersonalDeathZone.AreaOfEffect._AreaOfEffect__onAreaGOLoaded (Runtime class dictionary)
- PersonalDeathZone.AreaOfEffect - **DECLARES_PROPERTY** -> PersonalDeathZone.AreaOfEffect._isMarkersManagerReady (Runtime property descriptor)
- PersonalDeathZone.AreaOfEffect - **DECLARES_METHOD** -> PersonalDeathZone.AreaOfEffect._showMarker (Runtime class dictionary)
- PersonalDeathZone.AreaOfEffect - **DECLARES_METHOD** -> PersonalDeathZone.AreaOfEffect.onLeaveWorld (Runtime class dictionary)
- PersonalDeathZone.AreaOfEffect - **DECLARES_METHOD** -> PersonalDeathZone.AreaOfEffect._isAttackerEnemy (Runtime class dictionary)
- PersonalDeathZone.AreaOfEffect - **DECLARES_METHOD** -> PersonalDeathZone.AreaOfEffect._AreaOfEffect__destroyAreaGO (Runtime class dictionary)
- PersonalDeathZone - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- PersonalDeathZone - **IMPORTS** -> TriggersManager (Runtime module namespace reference)
- PersonalDeathZone.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PersonalDeathZone - **IMPORTS** -> Math (Runtime module namespace reference)
- PersonalDeathZone.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_PROPERTY** -> PersonalDeathZone.IBattleSessionProvider.dynamic (Runtime property descriptor)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_PROPERTY** -> PersonalDeathZone.IBattleSessionProvider.battleCache (Runtime property descriptor)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_PROPERTY** -> PersonalDeathZone.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.start (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.exit (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_PROPERTY** -> PersonalDeathZone.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.stop (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_PROPERTY** -> PersonalDeathZone.IBattleSessionProvider.shared (Runtime property descriptor)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_PROPERTY** -> PersonalDeathZone.IBattleSessionProvider.invitations (Runtime property descriptor)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.getCtx (Runtime class dictionary)
- PersonalDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> PersonalDeathZone.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- PersonalDeathZone - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- PersonalDeathZone.PersonalDeathZone - **INHERITS** -> AreaOfEffect.AreaOfEffect (Runtime class __bases__)
- PersonalDeathZone.PersonalDeathZone - **INHERITS** -> TriggersManager.ITriggerListener (Runtime class __bases__)
- PersonalDeathZone.PersonalDeathZone - **DECLARES_PROPERTY** -> PersonalDeathZone.PersonalDeathZone.adjustedDelay (Runtime property descriptor)
- PersonalDeathZone.PersonalDeathZone - **DECLARES_METHOD** -> PersonalDeathZone.PersonalDeathZone.onTriggerDeactivated (Runtime class dictionary)
- PersonalDeathZone.PersonalDeathZone - **DECLARES_METHOD** -> PersonalDeathZone.PersonalDeathZone._isOwnTrigger (Runtime class dictionary)
- PersonalDeathZone.PersonalDeathZone - **DECLARES_METHOD** -> PersonalDeathZone.PersonalDeathZone._hideMarker (Runtime class dictionary)
- PersonalDeathZone.PersonalDeathZone - **DECLARES_METHOD** -> PersonalDeathZone.PersonalDeathZone.onEnterWorld (Runtime class dictionary)
- PersonalDeathZone.PersonalDeathZone - **DECLARES_METHOD** -> PersonalDeathZone.PersonalDeathZone.onTriggerActivated (Runtime class dictionary)
- PersonalDeathZone.PersonalDeathZone - **DECLARES_PROPERTY** -> PersonalDeathZone.PersonalDeathZone._guiController (Runtime property descriptor)
- PersonalDeathZone.PersonalDeathZone - **DECLARES_PROPERTY** -> PersonalDeathZone.PersonalDeathZone.delay (Runtime property descriptor)
- PersonalDeathZone.PersonalDeathZone - **DECLARES_METHOD** -> PersonalDeathZone.PersonalDeathZone._showMarker (Runtime class dictionary)
- PersonalDeathZone.PersonalDeathZone - **DECLARES_METHOD** -> PersonalDeathZone.PersonalDeathZone._onVehicleKilled (Runtime class dictionary)
- PersonalDeathZone.PersonalDeathZone - **DECLARES_METHOD** -> PersonalDeathZone.PersonalDeathZone.onLeaveWorld (Runtime class dictionary)