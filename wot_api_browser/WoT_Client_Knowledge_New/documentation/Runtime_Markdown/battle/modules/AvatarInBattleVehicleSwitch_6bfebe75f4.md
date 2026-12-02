# AvatarInBattleVehicleSwitch

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/AvatarInBattleVehicleSwitch
- **Objects:** 59
- **Updated:** 2026-12-02 10:56:37

## Objects

### AvatarInBattleVehicleSwitch

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInBattleVehicleSwitch.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "AvatarInBattleVehicleSwitch", 
    "IBattleSessionProvider", 
    "ScriptComponent", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 195, 
  "attribute_names": [
    "ACHIEVEMENT_CONDITIONS_EXT", 
    "ADDITIONAL_XP_POSTBATTLE", 
    "AFL_ENABLED", 
    "AI_ONLY_VICTORY", 
    "ALLY_STUN_PENALTY", 
    "ALLY_STUN_TEAM_KILL", 
    "ALLY_TEAM_KILL", 
    "ALL_TRACERS_VISIBLE", 
    "ANONYMIZER", 
    "ANONYMIZER_ENEMY_TEAM", 
    "ARENA_COMMANDS", 
    "ARENA_INFO", 
    "AUTOSHOOT_RELAXATION", 
    "AVATAR_QUESTS", 
    "BALANCE_BATTLE_MODIFIERS", 
    "BATTLEROYALE", 
    "BATTLE_NOTIFIER", 
    "BECOME_AN_OBSERVER_AFTER_DEATH", 
    "BOOSTERS", 
    "CLAN_BOOSTERS", 
    "COMMENDATIONS_LIVE_TAGS", 
    "COMMENDATIONS_MESSAGES", 
    "COMMON_CHAT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CONE_VISIBILITY", 
    "CREDITS", 
    "CREW_IMMUNE_TO_DAMAGE", 
    "CREW_XP", 
    "CUSTOMIZATION_PROGRESSION", 
    "CUSTOM_ALLY_DAMAGE_EFFECT", 
    "CYBERSPORT_RATING", 
    "DAILY_MULTIPLIED_XP", 
    "DAILY_QUESTS", 
    "DAMAGE_VEHICLE", 
    "DEATHZONES", 
    "DEATH_ZONES", 
    "DESTRUCTIBLE_ENTITIES", 
    "DETAILED_XP", 
    "DISABLE_ARENA_REUSE", 
    "DISABLE_ARTY_AIMING_MODE", 
    "DISABLE_AUTO_AIM", 
    "DISABLE_DEFAULT_SIXTH_SENSE", 
    "DISABLE_SNIPER_AIMING_MODE", 
    "DISABLE_TURRET_DETACH", 
    "DISABLE_VISUAL_SCRIPT", 
    "DOG_TAG", 
    "DONT_SHOW_BATTLE_RESULTS_IMMEDIATELY", 
    "DOSSIER_15X15", 
    "DOSSIER_30X30", 
    "DOSSIER_7X7", 
    "DOSSIER_ACHIEVEMENTS", 
    "DOSSIER_ACHIEVEMENTS_15X15", 
    "DOSSIER_ACHIEVEMENTS_7X7", 
    "DOSSIER_ACHIEVEMENTS_EPIC_BATTLE", 
    "DOSSIER_ACHIEVEMENTS_FALLOUT", 
    "DOSSIER_ACHIEVEMENTS_RANKED15X15", 
    "DOSSIER_ACHIEVEMENTS_RATED7X7", 
    "DOSSIER_ACHIEVEMENTS_SORTIE", 
    "DOSSIER_CLAN", 
    "DOSSIER_EPIC_BATTLE", 
    "DOSSIER_FALLOUT", 
    "DOSSIER_FORT_BATTLE", 
    "DOSSIER_GLOBAL_MAP", 
    "DOSSIER_KILL_LIST", 
    "DOSSIER_MARKS_ON_GUN", 
    "DOSSIER_MARK_OF_MASTERY", 
    "DOSSIER_MAX15X15", 
    "DOSSIER_MAX30X30", 
    "DOSSIER_MAX7X7", 
    "DOSSIER_MAXFALLOUT", 
    "DOSSIER_MAXFORTBATTLE", 
    "DOSSIER_MAXRANKED", 
    "DOSSIER_MAXRATED7X7", 
    "DOSSIER_MAXSORTIE", 
    "DOSSIER_MAX_EPIC_BATTLE", 
    "DOSSIER_RANKED", 
    "DOSSIER_RATED7X7", 
    "DOSSIER_SORTIE", 
    "DOSSIER_TOTAL", 
    "DYN_SQUADS", 
    "EPIC", 
    "EVENT_BOOSTERS", 
    "EXTENDED_SPG_MECHANICS", 
    "EXTERNAL_WINNER_PROCESSOR", 
    "FAIRPLAY", 
    "FLAG_MECHANICS", 
    "FOLLOW_WINNER", 
    "FORCE_AI", 
    "FORCE_DROWN", 
    "FORT_BATTLE", 
    "FREE_AMMO", 
    "FREE_BATTLE_RESOURCES", 
    "FREE_XP", 
    "GRINCH", 
    "HEALTH_BROADCAST", 
    "HIGHLIGHT_BOTS_AS_PLAYERS_IN_BC", 
    "HOLIDAY_OPS_BONUSES", 
    "INFINITE_AMMO", 
    "INTERACTIVE_STATS", 
    "IN_BATTLE_UPGRADES", 
    "IN_BATTLE_XP", 
    "LASER_SIGHT", 
    "LAST_STAND", 
    "LIFT_OVER", 
    "LOG_ALL_VEHICLES", 
    "LOOT", 
    "LOOT_DROP", 
    "MAPBOX", 
    "MATCHMAKER_STATS", 
    "META", 
    "MULTITEAMS", 
    "NOVICE_STATS", 
    "NO_ALLY_DAMAGE", 
    "NO_ART_PREPARATION", 
    "NO_EMPTY_VITAL_HISTORY", 
    "NO_PREBATTLE_MARKERS", 
    "NO_PREFAB_EFFECTS", 
    "NO_RECONNECT", 
    "NO_REMOVE_RENTED_STYLE", 
    "OBSERVER_INFO", 
    "OBSERVER_SEES_ALL", 
    "OVERRIDE_BONUS_CAPS", 
    "OVERTIME_MECHANIC", 
    "PET_SYSTEM_BONUSES", 
    "PIGGY_BANK_CREDITS", 
    "PIGGY_BANK_FREE_XP", 
    "PLAYER_RANK_MECHANICS", 
    "PLAYER_SATISFACTION_RATING", 
    "POINTS_OF_INTEREST", 
    "PREM_CREDITS", 
    "PREM_DYN_CURRENCIES", 
    "PREM_QUESTS", 
    "PREM_SQUAD_CREDITS", 
    "PREM_TMEN_XP", 
    "PREM_VEHICLE", 
    "PREM_XP", 
    "PRESTIGE_SYSTEM", 
    "PRESTIGE_SYSTEM_HUD", 
    "PRE_BATTLE_HIGHLIGHTS", 
    "PROTECTION_ZONE", 
    "QUESTS", 
    "RADAR", 
    "RAGE_MECHANICS", 
    "RANKED", 
    "RANSOM_IN", 
    "RANSOM_OUT", 
    "RECOVERY_MECHANIC", 
    "REFSYSTEM_20_BONUS", 
    "REF_SYSTEM_BONUS", 
    "RENT_BATTLES_COUNTED", 
    "REPAIR_MECHANICS", 
    "RESOURCE_POINTS", 
    "RESPAWN", 
    "RESULTS", 
    "REWARD_FOR_ACHIEVEMENT", 
    "RIGGED_BATTLE_PENALTY", 
    "ROLE_SYSTEM", 
    "RTS_COMPONENT", 
    "SAFE_TO_LEAVE", 
    "SECTOR_MECHANICS", 
    "SERVER_REPLAY", 
    "SPAM_PROTECTION", 
    "SPAWN_KEY_POINTS", 
    "SQUADS", 
    "SQUAD_MULTITEAMS", 
    "SQUAD_XP", 
    "STAT_TRACKERS_STATS", 
    "STEP_REPAIR_MECHANIC", 
    "SUPPORT_AI", 
    "SWITCH_SETUPS", 
    "TEAM_HEALTH_BAR", 
    "TKILL_RATING", 
    "TRIGGERS", 
    "VEHICLES_AREA_MARKER", 
    "VEHICLES_SPAWN_LIST_STORAGE", 
    "VEHICLE_IN_BATTLE_SELECTION", 
    "VEHICLE_NO_DAMAGE_FROM_STATICS", 
    "VEHICLE_REMOVAL", 
    "VICTORY_DEFEAT_MESSAGE", 
    "VISION_OVERRIDE", 
    "VPP_MODIFICATIONS", 
    "W2GT", 
    "WIN_POINTS_MECHANICS", 
    "WOT_PLUS_PRO_BOOST", 
    "XP", 
    "_ARENA_BONUS_TYPE_CAPS__RULES", 
    "_typeToCaps", 
    "check", 
    "checkAll", 
    "checkAny", 
    "get", 
    "init"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "REQUIRED_BONUS_CAP", 
    "_AvatarInBattleVehicleSwitch__sessionProvider", 
    "_AvatarInBattleVehicleSwitch__updateAllVehsList", 
    "_AvatarInBattleVehicleSwitch__updateCurrentVehicle", 
    "_onAvatarReady", 
    "chooseVehicle", 
    "confirmSelection", 
    "set_spawnInfoForVehicle", 
    "set_vehicleSpawnList", 
    "switchSetup"
  ], 
  "bases": [
    "script_component.ScriptComponent.ScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch._AvatarInBattleVehicleSwitch__updateAllVehsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch._AvatarInBattleVehicleSwitch__updateCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch.chooseVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch.confirmSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch.set_spawnInfoForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch.set_vehicleSpawnList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch.switchSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCD, groupId, layoutIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Controls and Input, Social Features and Communication

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Security and Validation, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Replays and Battle Recording, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Vehicles

### AvatarInBattleVehicleSwitch.ScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "REQUIRED_BONUS_CAP", 
    "_ScriptComponent__checkBonusCaps", 
    "_ScriptComponent__onAvatarReady", 
    "_ScriptComponent__sessionProvider", 
    "_isAvatarReady", 
    "_onAvatarReady", 
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.StaticScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### AvatarInBattleVehicleSwitch.ScriptComponent._ScriptComponent__checkBonusCaps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.ScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### AvatarInBattleVehicleSwitch.ScriptComponent._ScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.ScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### AvatarInBattleVehicleSwitch.ScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInBattleVehicleSwitch.ScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### AvatarInBattleVehicleSwitch.ScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.ScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### AvatarInBattleVehicleSwitch.ScriptComponent.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.ScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### AvatarInBattleVehicleSwitch.ScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInBattleVehicleSwitch.ScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

## Relationships

- AvatarInBattleVehicleSwitch.ScriptComponent - **INHERITS** -> BigWorld.StaticScriptComponent (Runtime class __bases__)
- AvatarInBattleVehicleSwitch.ScriptComponent - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.ScriptComponent._onAvatarReady (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.ScriptComponent - **DECLARES_PROPERTY** -> AvatarInBattleVehicleSwitch.ScriptComponent._isAvatarReady (Runtime property descriptor)
- AvatarInBattleVehicleSwitch.ScriptComponent - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.ScriptComponent.onEnterWorld (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.ScriptComponent - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.ScriptComponent._ScriptComponent__checkBonusCaps (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.ScriptComponent - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.ScriptComponent.onLeaveWorld (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.ScriptComponent - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.ScriptComponent._ScriptComponent__onAvatarReady (Runtime class dictionary)
- AvatarInBattleVehicleSwitch - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AvatarInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch - **INHERITS** -> script_component.ScriptComponent.ScriptComponent (Runtime class __bases__)
- AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch._onAvatarReady (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch.switchSetup (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch.set_vehicleSpawnList (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch.chooseVehicle (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch._AvatarInBattleVehicleSwitch__updateAllVehsList (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch._AvatarInBattleVehicleSwitch__updateCurrentVehicle (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch.confirmSelection (Runtime class dictionary)
- AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch - **DECLARES_METHOD** -> AvatarInBattleVehicleSwitch.AvatarInBattleVehicleSwitch.set_spawnInfoForVehicle (Runtime class dictionary)