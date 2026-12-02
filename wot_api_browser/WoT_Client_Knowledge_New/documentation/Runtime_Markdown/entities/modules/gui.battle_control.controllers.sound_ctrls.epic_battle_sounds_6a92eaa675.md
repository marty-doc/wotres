# gui.battle_control.controllers.sound_ctrls.epic_battle_sounds

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.sound_ctrls.epic_battle_sounds
- **Objects:** 109
- **Updated:** 2026-12-02 11:04:14

## Objects

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/sound_ctrls/epic_battle_sounds.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "BATTLE_EVENT_TYPE", 
    "BaseEfficiencySoundPlayer", 
    "EPIC_CONSTS", 
    "EPIC_SOUND", 
    "EQUIPMENT_STAGES", 
    "EpicBattleSoundController", 
    "EpicShotsResultSoundsController", 
    "FLBattleReservesModifier", 
    "IBattleSessionProvider", 
    "PROGRESS_CIRCLE_TYPE", 
    "ShotsResultSoundController", 
    "SoundGroups", 
    "SoundPlayersController", 
    "VEHICLE_VIEW_STATE", 
    "VHF", 
    "VehicleStateSoundPlayer", 
    "_DeathZoneSoundPlayer", 
    "_EquipmentSoundPlayer", 
    "_MineFieldSoundPlayer", 
    "_RepairPointAndRegenerationKitSoundPlayer", 
    "_StealthSoundPlayer", 
    "_UnderFireSoundPlayer", 
    "absolute_import", 
    "dependency", 
    "getSoundNotifications", 
    "vehicles"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ALL", 
    "BASE_CAPTURE_BLOCKED", 
    "BASE_CAPTURE_DROPPED", 
    "BASE_CAPTURE_POINTS", 
    "CRIT", 
    "CRITS_EVENTS", 
    "DAMAGE", 
    "DAMAGE_EVENTS", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "DETECTED", 
    "DISCLOSED_ATTACK_REASON_IDS", 
    "ENEMY_SECTOR_CAPTURED", 
    "EQUIPMENT_EVENTS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_IF_TARGET_INVISIBLE", 
    "INSPIRE_ASSIST", 
    "KILL", 
    "LS_GAMEPLAY_ACTION", 
    "MULTI_STUN", 
    "POINTS_EVENTS", 
    "RADIO_ASSIST", 
    "RECEIVED_CRIT", 
    "RECEIVED_DAMAGE", 
    "SMOKE_ASSIST", 
    "SPOTTED", 
    "STUN_ASSIST", 
    "STUN_EVENTS", 
    "TANKING", 
    "TARGET_EVENTS", 
    "TARGET_POINTS_EVENTS", 
    "TARGET_VISIBILITY", 
    "TRACK_ASSIST", 
    "VEHICLE_HEALTH_ADDED", 
    "VISIBILITY_EVENTS", 
    "packCrits", 
    "packDamage", 
    "packVisibility", 
    "unpackAttackReason", 
    "unpackCrits", 
    "unpackDamage", 
    "unpackEntityDamage", 
    "unpackVisibility"
  ], 
  "bases": []
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE.packCrits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE.packDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE.packVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isVisible, isDirect, isRoleAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Sound and Audio, Battle Logic, Detection and Visibility, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE.unpackAttackReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE.unpackCrits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedCrits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE.unpackDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE.unpackEntityDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Sound and Audio, Battle Logic, BigWorld Engine, Damage and Destruction

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE.unpackVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedVisibility)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Sound and Audio, Battle Logic, Detection and Visibility, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BaseEfficiencySoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BaseEfficiencySoundPlayer__sessionProvider", 
    "_onEfficiencyReceived", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BaseEfficiencySoundPlayer._onEfficiencyReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BaseEfficiencySoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BaseEfficiencySoundPlayer._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BaseEfficiencySoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BaseEfficiencySoundPlayer._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BaseEfficiencySoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.EPIC_CONSTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "BASE_NEGATIVE_STATE", 
    "BASE_NEUTRAL_STATE", 
    "BASE_POSITIVE_STATE", 
    "BATTLE_LOST", 
    "BATTLE_WON", 
    "BAYONET_MESSAGE_ATK", 
    "BAYONET_MESSAGE_DEF", 
    "BOMBING_WARNING", 
    "DEFENDERS_REINFORCED_ATK", 
    "DEFENDERS_REINFORCED_DEF", 
    "HQ_BATTLE_START_ATK", 
    "HQ_BATTLE_START_DEF", 
    "HQ_DESTROYED_ATK", 
    "HQ_DESTROYED_DEF", 
    "LANE_1", 
    "LANE_2", 
    "LANE_3", 
    "MSG_HQ_ATTACK_ATK", 
    "MSG_HQ_ATTACK_DEF", 
    "MSG_OBJECTIVE_BASE_ATK", 
    "MSG_OBJECTIVE_BASE_DEF", 
    "MSG_OBJECTIVE_HQ_ATK", 
    "MSG_OBJECTIVE_HQ_DEF", 
    "MSG_OVERTIME", 
    "MSG_ZONE_CONTESTED_ATK", 
    "MSG_ZONE_CONTESTED_DEF", 
    "OTHERZONE_TRANSITION_ATK", 
    "OTHERZONE_TRANSITION_DEF", 
    "PLAYER_LANE_LIMIT_REACHED", 
    "PRIMARY_BASE_MISSION", 
    "PRIMARY_EMPTY_MISSION", 
    "PRIMARY_HQ_MISSION", 
    "PRIMARY_REGROUP_MISSION", 
    "PRIMARY_WAYPOINT_MISSION", 
    "PROTECTION_ZONE_WARNING", 
    "RANK_MESSAGE", 
    "RECOVERY_ACTIVE", 
    "RECOVERY_AVAILABLE", 
    "RECOVERY_BLOCKED", 
    "RECOVERY_CANCELED", 
    "RECOVERY_UNAVAILABLE", 
    "RESUPPLY_BLOCKED", 
    "RESUPPLY_FULL", 
    "RESUPPLY_READY", 
    "SECTOR_BOMBING", 
    "SECTOR_CAPTURED", 
    "SECTOR_CLOSED", 
    "SECTOR_CLOSING", 
    "SECTOR_FIGHTING", 
    "SELECTED_UI_MODE", 
    "SPECIFIC_TIME", 
    "SPECIFIC_TIME_POSITIVE", 
    "SPECTATOR_MODE_DEATHCAM", 
    "SPECTATOR_MODE_FOLLOW", 
    "SPECTATOR_MODE_FREECAM", 
    "SPECTATOR_VIEW_STATES", 
    "SPG_LIMIT_REACHED", 
    "TARGET_BASE", 
    "TARGET_HQ", 
    "TARGET_NONE", 
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER", 
    "TOP_RANK", 
    "UI_MODE_ATTACKER", 
    "UI_MODE_DEFENDER", 
    "ZONE_DEATH_TIMER_DELAY", 
    "ZONE_TRANSITION_ATK", 
    "ZONE_TRANSITION_DEF", 
    "ZONE_TRANSITION_MESSAGE_ATK", 
    "ZONE_TRANSITION_MESSAGE_DEF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.EPIC_SOUND

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "BF_EB_AIRSTRIKE_ATK", 
    "BF_EB_AIRSTRIKE_DEF", 
    "BF_EB_AIR_STRIKE_WARNING", 
    "BF_EB_AIR_SUPPORT", 
    "BF_EB_ALL_ENEMIES_DESTROYED", 
    "BF_EB_BASE_CAPTURE_SIREN_SOUND", 
    "BF_EB_CLOSED_ZONE_ARTILLERY", 
    "BF_EB_ENTER_CLOSED_ZONE", 
    "BF_EB_ENTER_PROTECTION_ZONE", 
    "BF_EB_EQUIPMENT_SOUND_LIST", 
    "BF_EB_GENERAL", 
    "BF_EB_GLOBAL_MESSAGE", 
    "BF_EB_HQ_DESTROYED_ATK_OR_DEF", 
    "BF_EB_LANDING_ZONE_PROTECTION", 
    "BF_EB_MAIN_OBJECTIVES_ALL_DOWN", 
    "BF_EB_MAIN_OBJECTIVES_ONE_DESTROYED", 
    "BF_EB_MAIN_OBJECTIVES_ONLY_ONE_LEFT", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_ATK", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_DEF", 
    "BF_EB_NEW_OBJECTIVE", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_ATK", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_DEF", 
    "BF_EB_RANK_UP", 
    "BF_EB_RECOVERY_CANCELED", 
    "BF_EB_RECOVERY_REQUESTED", 
    "BF_EB_RECOVERY_SUCCESSFUL", 
    "BF_EB_REINFORCEMENTS_ARRIVED", 
    "BF_EB_REINFORCEMENTS_CEASED", 
    "BF_EB_RETREAT_SUCCESSFUL", 
    "BF_EB_SPECIFIC_TIME", 
    "BF_EB_START_BATTLE", 
    "BF_EB_STOP_TICKING", 
    "BF_EB_TIME_OUT", 
    "BF_EB_VO_MESSAGES", 
    "BF_EB_WPN_ZONE_PROTECTION", 
    "BF_EB_ZONE_CAPTURED_ATK", 
    "BF_EB_ZONE_CAPTURED_DEF", 
    "BF_EB_ZONE_CONTESTED_ATK", 
    "BF_EB_ZONE_CONTESTED_DEF", 
    "EB_ABILITY_MINEFIELD_APPLY", 
    "EB_ABILITY_MINEFIELD_BLOCK", 
    "EB_ABILITY_MINEFIELD_HITS_TARGET", 
    "EB_ABILITY_RENOVATION_COMPLETED", 
    "EB_ABILITY_STEALTH_START", 
    "EB_ABILITY_STEALTH_STOP", 
    "EB_READY_FOR_DEPLOYMENT", 
    "EB_TANKS_UNLOCKED", 
    "EB_UI_ADD_TIME_EMERGENCE", 
    "EB_UI_CANNON_DESTRUCTION_CROSS", 
    "EB_UI_CANNON_DESTRUCTION_DISAPPEARANCE", 
    "EB_UI_CANNON_DESTRUCTION_EMERGENCE", 
    "EB_UI_REPPAIR_POINT_COMPLETED", 
    "EB_UI_REPPAIR_POINT_PROGRESS", 
    "EB_UI_REPPAIR_POINT_PROGRESS_STOP", 
    "EB_VO_RESERVE_UNLOCKED", 
    "EB_VO_RESERVE_UPGRADED", 
    "EB_VO_TANKS_UNLOCKED", 
    "EPIC_MSG_SOUNDS_ENABLED", 
    "EQUIPMENT_ACTIVATED", 
    "GAMEMODE_DEFAULT", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "GUI_MAIN_AWARD", 
    "GUI_REWARD_SCREEN", 
    "HANGAR", 
    "PROGRESS_PAGE_ENTER", 
    "PROGRESS_PAGE_EXIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.EQUIPMENT_STAGES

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

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.EQUIPMENT_STAGES.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.EQUIPMENT_STAGES"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.EpicBattleSoundController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "playSoundNotification"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.EpicBattleSoundController.playSoundNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.EpicBattleSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.EpicShotsResultSoundsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getDestructibleHitResultSound"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.EpicShotsResultSoundsController.getDestructibleHitResultSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.EpicShotsResultSoundsController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.FLBattleReservesModifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FAST", 
    "RANDOM", 
    "STANDARD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider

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

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Sound and Audio, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Battle Logic, Visual Effects, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider"
}

**Additional Topics:** Sound and Audio, Ballistics and Shells, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.PROGRESS_CIRCLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "RESUPPLY_CIRCLE", 
    "SECTOR_BASE_CIRCLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ENEMY_AND_CHASSIS_DAMAGED_BY_PROJECTILE", 
    "ENEMY_AND_GUN_DAMAGED_BY_PROJECTILE", 
    "ENEMY_DAMAGED_BY_DIRECT_EXPLOSION", 
    "ENEMY_DAMAGED_BY_NEAR_EXPLOSION", 
    "ENEMY_DAMAGED_BY_NOT_PIERCING", 
    "ENEMY_DAMAGED_BY_PROJECTILE", 
    "ENEMY_NOT_DAMAGED_AND_NOT_PIERCED", 
    "ENEMY_NOT_DAMAGED_ATTEMPT", 
    "ENEMY_NOT_DAMAGED_ATTEMPT_AND_CHASSIS_DAMAGED", 
    "ENEMY_NOT_DAMAGED_ATTEMPT_AND_GUN_DAMAGED", 
    "ENEMY_NOT_DAMAGED_BY_NEAR_EXPLOSION", 
    "ENEMY_NOT_DAMAGED_NO_ATTEMPT", 
    "ENEMY_NOT_DAMAGED_NO_ATTEMPT_AND_CHASSIS_DAMAGED", 
    "ENEMY_NOT_DAMAGED_NO_ATTEMPT_AND_GUN_DAMAGED", 
    "ENEMY_RICOCHET", 
    "_ARMOR_SCREEN_FLAGS", 
    "_DEFAULT_EVENT_PREFIX", 
    "_FREQUENT_EVENT_PREFIX", 
    "_SHOT_RESULT_SOUND_PRIORITIES", 
    "_ShotsResultSoundController__invalidateCurrentVehicle", 
    "_ShotsResultSoundController__sessionProvider", 
    "getBestShotResultSound", 
    "getBestSoundEventName", 
    "getControllerID", 
    "getVehicleHitResultSound", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "skeletons.gui.sounds.IShotsResultSoundController"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController._ShotsResultSoundController__invalidateCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController.getBestShotResultSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currBest, newSoundName, otherData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController.getBestSoundEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bestSound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController.getVehicleHitResultSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enemyVehID, hitFlags, enemiesHitCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.SoundPlayersController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "destroy", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.SoundPlayersController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.SoundPlayersController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.SoundPlayersController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.SoundPlayersController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.VEHICLE_VIEW_STATE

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

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.VHF

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "ARMOR_WITH_ZERO_DF_NOT_PIERCED_BY_PROJECTILE", 
    "ARMOR_WITH_ZERO_DF_PIERCED_BY_EXPLOSION", 
    "ARMOR_WITH_ZERO_DF_PIERCED_BY_PROJECTILE", 
    "ATTACK_IS_COMPRESSION", 
    "ATTACK_IS_DIRECT_PROJECTILE", 
    "ATTACK_IS_EXTERNAL_EXPLOSION", 
    "ATTACK_IS_RICOCHET_PROJECTILE", 
    "CHASSIS_DAMAGED_BY_EXPLOSION", 
    "CHASSIS_DAMAGED_BY_PROJECTILE", 
    "CHASSIS_DAMAGED_BY_RAMMING", 
    "DEVICE_DAMAGED_BY_EXPLOSION", 
    "DEVICE_DAMAGED_BY_PROJECTILE", 
    "DEVICE_NOT_PIERCED_BY_PROJECTILE", 
    "DEVICE_PIERCED_BY_EXPLOSION", 
    "DEVICE_PIERCED_BY_PROJECTILE", 
    "FIRE_STARTED", 
    "GUN_DAMAGED_BY_EXPLOSION", 
    "GUN_DAMAGED_BY_PROJECTILE", 
    "HAS_DESTRUCTIBLE_TARGET", 
    "IS_ANY_DAMAGE_MASK", 
    "IS_ANY_IMPACT_MASK", 
    "IS_ANY_PIERCING_BY_PROJECTILE_MASK", 
    "IS_ANY_PIERCING_DAMAGE_PROJECTILE_MASK", 
    "IS_ANY_PIERCING_MASK", 
    "IS_SHELL_HIT_TO_VEHICLE_MASK", 
    "MATERIAL_WITH_POSITIVE_DF_NOT_PIERCED_BY_PROJECTILE", 
    "MATERIAL_WITH_POSITIVE_DF_NOT_PIERCED_WITH_DAMAGE_BY_PROJECTILE", 
    "MATERIAL_WITH_POSITIVE_DF_PIERCED_BY_EXPLOSION", 
    "MATERIAL_WITH_POSITIVE_DF_PIERCED_BY_PROJECTILE", 
    "RICOCHET", 
    "STUN_STARTED", 
    "VEHICLE_KILLED", 
    "VEHICLE_WAS_DEAD_BEFORE_ATTACK", 
    "_binFlagNamesByVals"
  ], 
  "bases": [
    "constants.BIN_FLAGS"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.VehicleStateSoundPlayer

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

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.VehicleStateSoundPlayer._onSwitchViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.VehicleStateSoundPlayer"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.VehicleStateSoundPlayer._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.VehicleStateSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.VehicleStateSoundPlayer._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.VehicleStateSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.VehicleStateSoundPlayer._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.VehicleStateSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._DeathZoneSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_onVehicleStateUpdated"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._DeathZoneSoundPlayer._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._DeathZoneSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_EquipmentSoundPlayer__getEventName", 
    "_EquipmentSoundPlayer__onCombatEquipmentUsed", 
    "_EquipmentSoundPlayer__onEquipmentUpdated", 
    "_EquipmentSoundPlayer__onPlayerRankUpdated", 
    "_EquipmentSoundPlayer__sessionProvider", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer._EquipmentSoundPlayer__getEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, Events and Handlers

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer._EquipmentSoundPlayer__onCombatEquipmentUsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shooterID, eqID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Sound and Audio, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer._EquipmentSoundPlayer__onEquipmentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer._EquipmentSoundPlayer__onPlayerRankUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, Damage and Destruction

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Battle Logic, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._MineFieldSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_onEfficiencyReceived"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._MineFieldSoundPlayer._onEfficiencyReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._MineFieldSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_RepairPointAndRegenerationKitSoundPlayer__onCircleStatusChanged", 
    "_RepairPointAndRegenerationKitSoundPlayer__onVehicleEntered", 
    "_RepairPointAndRegenerationKitSoundPlayer__onVehicleLeft", 
    "_RepairPointAndRegenerationKitSoundPlayer__playResupplyReady", 
    "_RepairPointAndRegenerationKitSoundPlayer__playResupplyStop", 
    "_RepairPointAndRegenerationKitSoundPlayer__sessionProvider", 
    "_RepairPointAndRegenerationKitSoundPlayer__stopHealingEvent", 
    "_onSwitchViewPoint", 
    "_onVehicleStateUpdated", 
    "_subscribe", 
    "_unsubscribe", 
    "destroy"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer._RepairPointAndRegenerationKitSoundPlayer__onCircleStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, type_, pointIdx, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer._RepairPointAndRegenerationKitSoundPlayer__onVehicleEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, type_, pointIdx, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer._RepairPointAndRegenerationKitSoundPlayer__onVehicleLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, type_, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer._RepairPointAndRegenerationKitSoundPlayer__playResupplyReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer._RepairPointAndRegenerationKitSoundPlayer__playResupplyStop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer._RepairPointAndRegenerationKitSoundPlayer__stopHealingEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer._onSwitchViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._StealthSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_StealthSoundPlayer__stopEvent", 
    "_onSwitchViewPoint", 
    "_onVehicleStateUpdated", 
    "destroy"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._StealthSoundPlayer._StealthSoundPlayer__stopEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._StealthSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._StealthSoundPlayer._onSwitchViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._StealthSoundPlayer"
}

**Additional Topics:** User Interface, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._StealthSoundPlayer._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._StealthSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._StealthSoundPlayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._StealthSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._UnderFireSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_onVehicleStateUpdated"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._UnderFireSoundPlayer._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._UnderFireSoundPlayer"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.getSoundNotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (avatar=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE.packCrits (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE.packDamage (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE.unpackEntityDamage (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE.unpackCrits (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE.unpackAttackReason (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE.unpackVisibility (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE.unpackDamage (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BATTLE_EVENT_TYPE.packVisibility (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.EPIC_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._MineFieldSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._MineFieldSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._MineFieldSoundPlayer._onEfficiencyReceived (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController - **INHERITS** -> skeletons.gui.sounds.IShotsResultSoundController (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController.getBestShotResultSound (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController.getBestSoundEventName (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController._ShotsResultSoundController__invalidateCurrentVehicle (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.ShotsResultSoundController.getVehicleHitResultSound (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.EQUIPMENT_STAGES - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._DeathZoneSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._DeathZoneSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._DeathZoneSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.VehicleStateSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.VehicleStateSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.VehicleStateSoundPlayer._onSwitchViewPoint (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.VehicleStateSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.VehicleStateSoundPlayer._subscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.VehicleStateSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.VehicleStateSoundPlayer._unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.VehicleStateSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.VehicleStateSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.EpicShotsResultSoundsController - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.EpicShotsResultSoundsController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.EpicShotsResultSoundsController.getDestructibleHitResultSound (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.EpicBattleSoundController - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.EpicBattleSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.EpicBattleSoundController.playSoundNotification (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BaseEfficiencySoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BaseEfficiencySoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BaseEfficiencySoundPlayer._subscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BaseEfficiencySoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BaseEfficiencySoundPlayer._unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BaseEfficiencySoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.BaseEfficiencySoundPlayer._onEfficiencyReceived (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer._EquipmentSoundPlayer__onPlayerRankUpdated (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer.init (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer.destroy (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer._EquipmentSoundPlayer__getEventName (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer._EquipmentSoundPlayer__onCombatEquipmentUsed (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._EquipmentSoundPlayer._EquipmentSoundPlayer__onEquipmentUpdated (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer._unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer._RepairPointAndRegenerationKitSoundPlayer__stopHealingEvent (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer._RepairPointAndRegenerationKitSoundPlayer__onVehicleLeft (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer._RepairPointAndRegenerationKitSoundPlayer__onVehicleEntered (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer._onSwitchViewPoint (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer._subscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer._RepairPointAndRegenerationKitSoundPlayer__onCircleStatusChanged (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer.destroy (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer._RepairPointAndRegenerationKitSoundPlayer__playResupplyReady (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._RepairPointAndRegenerationKitSoundPlayer._RepairPointAndRegenerationKitSoundPlayer__playResupplyStop (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.PROGRESS_CIRCLE_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.FLBattleReservesModifier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._StealthSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._StealthSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._StealthSoundPlayer._onSwitchViewPoint (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._StealthSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._StealthSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._StealthSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._StealthSoundPlayer.destroy (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._StealthSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._StealthSoundPlayer._StealthSoundPlayer__stopEvent (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.VHF - **INHERITS** -> constants.BIN_FLAGS (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.EPIC_SOUND - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._UnderFireSoundPlayer - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._UnderFireSoundPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds._UnderFireSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.SoundPlayersController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.SoundPlayersController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.SoundPlayersController.destroy (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.SoundPlayersController - **DECLARES_METHOD** -> gui.battle_control.controllers.sound_ctrls.epic_battle_sounds.SoundPlayersController.init (Runtime class dictionary)