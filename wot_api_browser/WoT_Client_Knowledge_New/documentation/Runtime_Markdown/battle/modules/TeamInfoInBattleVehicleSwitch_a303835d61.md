# TeamInfoInBattleVehicleSwitch

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/TeamInfoInBattleVehicleSwitch
- **Objects:** 60
- **Updated:** 2026-12-02 10:57:07

## Objects

### TeamInfoInBattleVehicleSwitch

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/TeamInfoInBattleVehicleSwitch.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "IBattleSessionProvider", 
    "ScriptComponent", 
    "TeamInfoInBattleVehicleSwitch", 
    "VehicleSelectionPlayerStatus", 
    "absolute_import", 
    "dependency", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS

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

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider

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

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Social Features and Communication, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.ScriptComponent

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

### TeamInfoInBattleVehicleSwitch.ScriptComponent._ScriptComponent__checkBonusCaps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.ScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### TeamInfoInBattleVehicleSwitch.ScriptComponent._ScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.ScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### TeamInfoInBattleVehicleSwitch.ScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoInBattleVehicleSwitch.ScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### TeamInfoInBattleVehicleSwitch.ScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.ScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### TeamInfoInBattleVehicleSwitch.ScriptComponent.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.ScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### TeamInfoInBattleVehicleSwitch.ScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.ScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "REQUIRED_BONUS_CAP", 
    "_TeamInfoInBattleVehicleSwitch__getNewValues", 
    "_TeamInfoInBattleVehicleSwitch__sessionProvider", 
    "_TeamInfoInBattleVehicleSwitch__setPositions", 
    "_TeamInfoInBattleVehicleSwitch__updateStatuses", 
    "_onAvatarReady", 
    "checkVehicleConfirmation", 
    "set_positions", 
    "set_statuses"
  ], 
  "bases": [
    "script_component.ScriptComponent.ScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch._TeamInfoInBattleVehicleSwitch__getNewValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (prevValues, newValues)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch._TeamInfoInBattleVehicleSwitch__setPositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch._TeamInfoInBattleVehicleSwitch__updateStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch.checkVehicleConfirmation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch.set_positions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch.set_statuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevValues)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.VehicleSelectionPlayerStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CONFIRMED", 
    "NOT_CONFIRMED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TeamInfoInBattleVehicleSwitch.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch - **INHERITS** -> script_component.ScriptComponent.ScriptComponent (Runtime class __bases__)
- TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch._onAvatarReady (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch._TeamInfoInBattleVehicleSwitch__setPositions (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch.set_statuses (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch._TeamInfoInBattleVehicleSwitch__getNewValues (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch._TeamInfoInBattleVehicleSwitch__updateStatuses (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch.set_positions (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.TeamInfoInBattleVehicleSwitch.checkVehicleConfirmation (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- TeamInfoInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.VehicleSelectionPlayerStatus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.dynamic (Runtime property descriptor)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.battleCache (Runtime property descriptor)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.start (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.exit (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.stop (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.shared (Runtime property descriptor)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_PROPERTY** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.invitations (Runtime property descriptor)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.getCtx (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.IBattleSessionProvider - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.ScriptComponent - **INHERITS** -> BigWorld.StaticScriptComponent (Runtime class __bases__)
- TeamInfoInBattleVehicleSwitch.ScriptComponent - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.ScriptComponent._onAvatarReady (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.ScriptComponent - **DECLARES_PROPERTY** -> TeamInfoInBattleVehicleSwitch.ScriptComponent._isAvatarReady (Runtime property descriptor)
- TeamInfoInBattleVehicleSwitch.ScriptComponent - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.ScriptComponent.onEnterWorld (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.ScriptComponent - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.ScriptComponent._ScriptComponent__checkBonusCaps (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.ScriptComponent - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.ScriptComponent.onLeaveWorld (Runtime class dictionary)
- TeamInfoInBattleVehicleSwitch.ScriptComponent - **DECLARES_METHOD** -> TeamInfoInBattleVehicleSwitch.ScriptComponent._ScriptComponent__onAvatarReady (Runtime class dictionary)