# gui.battle_control.controllers.repositories

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.battle_control.controllers.repositories
- **Objects:** 261
- **Updated:** 2026-12-02 11:04:14

## Objects

### gui.battle_control.controllers.repositories

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/repositories.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "ARENA_GUI_TYPE", 
    "AutoShootControllerFactory", 
    "BATTLE_CTRL_ID", 
    "BattleSessionSetup", 
    "ClassicControllersRepository", 
    "ControllersRepositoryByBonuses", 
    "DefaultAppearanceCacheController", 
    "DynamicControllersLocator", 
    "EventAppearanceCacheController", 
    "EventControllerRepository", 
    "IArenaController", 
    "IDynamicControllersLocator", 
    "ISharedControllersLocator", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "MapsTrainingAppearanceCacheController", 
    "MapsTrainingControllerRepository", 
    "PVEBaseControllerRepository", 
    "PrebattleHighlightsController", 
    "REUSABLE_BATTLE_CTRL_IDS", 
    "SharedControllersLocator", 
    "SharedControllersRepository", 
    "ShotsResultSoundController", 
    "StrongholdBattleSoundController", 
    "StrongholdControllerRepository", 
    "_ControllersLocator", 
    "_ControllersRepository", 
    "_EmptyRepository", 
    "_logger", 
    "absolute_import", 
    "aiming_sounds_ctrl", 
    "anonymizer_fakes_ctrl", 
    "arena_border_ctrl", 
    "arena_load_ctrl", 
    "avatar_stats_ctrl", 
    "battle_field_ctrl", 
    "battle_hints_ctrl", 
    "battle_notifier_ctrl", 
    "battle_spam_ctrl", 
    "callout_ctrl", 
    "chat_cmd_ctrl", 
    "commendations_messages_ctrl", 
    "consumables", 
    "deathzones_ctrl", 
    "debug_ctrl", 
    "default_maps_ctrl", 
    "dog_tags_ctrl", 
    "drr_scale_ctrl", 
    "dyn_squad_functional", 
    "feedback_adaptor", 
    "game_messages_ctrl", 
    "game_restrictions_msgs_ctrl", 
    "getBattleCtrlName", 
    "guiType", 
    "hit_direction_ctrl", 
    "ingame_help_ctrl", 
    "interfaces", 
    "kill_cam_ctrl", 
    "logging", 
    "map_zones_ctrl", 
    "msgs_ctrl", 
    "period_ctrl", 
    "perk_ctrl", 
    "personal_efficiency_ctrl", 
    "points_of_interest_ctrl", 
    "prebattle_setups_ctrl", 
    "prefab_effects_availability_ctrl", 
    "quest_progress_ctrl", 
    "registerBattleControllerRepo", 
    "spectator_ctrl", 
    "spotting_indicators_ctrl", 
    "team_bases_ctrl", 
    "team_health_bar_ctrl", 
    "typing", 
    "vehicle_passenger", 
    "vehicle_state_ctrl", 
    "vehicles_tracking", 
    "view_points_ctrl", 
    "vse_hud_settings_ctrl", 
    "w2gt_ctrl"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.AutoShootControllerFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_AUTO_SHOOT_CONTROLLERS_MAP", 
    "createAutoShootController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.AutoShootControllerFactory.createAutoShootController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.AutoShootControllerFactory"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.BATTLE_CTRL_ID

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.BattleSessionSetup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "arenaDP", 
    "arenaEntity", 
    "arenaVisitor", 
    "avatar", 
    "battleCtx", 
    "clear", 
    "gasAttackMgr", 
    "isReplayPlaying", 
    "isReplayRecording", 
    "registerArenaCtrl", 
    "registerViewComponentsCtrl", 
    "replayCtrl", 
    "sessionProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.BattleSessionSetup.arenaDP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.BattleSessionSetup"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.BattleSessionSetup.arenaEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.BattleSessionSetup"
}

**Additional Topics:** Battle Logic, Entities and Components, BigWorld Engine, User Interface

### gui.battle_control.controllers.repositories.BattleSessionSetup.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.BattleSessionSetup"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.BattleSessionSetup.battleCtx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.BattleSessionSetup"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.BattleSessionSetup.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.BattleSessionSetup"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.BattleSessionSetup.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.BattleSessionSetup"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.repositories.BattleSessionSetup.isReplayRecording

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.BattleSessionSetup"
}

**Additional Topics:** Replays and Battle Recording, Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.BattleSessionSetup.registerArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.BattleSessionSetup"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.BattleSessionSetup.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.BattleSessionSetup"
}

**Additional Topics:** User Interface, Entities and Components

### gui.battle_control.controllers.repositories.ClassicControllersRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getAppearanceCacheController", 
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ClassicControllersRepository._getAppearanceCacheController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.ClassicControllersRepository"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ClassicControllersRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.ClassicControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersRepository"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_DefaultAppearanceCacheController__cacheVehicle", 
    "_addListeners", 
    "_appearanceCache", 
    "_cacheAllVehicles", 
    "_cachePlayerGroupVehicles", 
    "_onPlayerGroupsUpdated", 
    "_precache", 
    "_removeListeners", 
    "_setCacheAppearanceFunc", 
    "addVehicleInfo", 
    "arenaLoadCompleted", 
    "getAppearance", 
    "getControllerID", 
    "invalidateVehiclesInfo", 
    "reloadAppearance", 
    "startControl", 
    "stopControl", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IAppearanceCacheController"
  ]
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._DefaultAppearanceCacheController__cacheVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vId, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Events and Handlers

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._cacheAllVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._cachePlayerGroupVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._onPlayerGroupsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._precache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Events and Handlers

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._setCacheAppearanceFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Entities and Components

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.getAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.reloadAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.DefaultAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "appearanceCache", 
    "battleField", 
    "battleHints", 
    "battleNotifier", 
    "commendationsMessagesController", 
    "deathScreen", 
    "debug", 
    "dogTags", 
    "dynSquads", 
    "gameNotifications", 
    "getControllerByID", 
    "maps", 
    "missions", 
    "overrideSettingsController", 
    "perks", 
    "playerGameModeData", 
    "pointsOfInterest", 
    "prebattleHighlightsController", 
    "prebattleSetup", 
    "progressTimer", 
    "progression", 
    "radar", 
    "repair", 
    "respawn", 
    "shotsResultSound", 
    "soundPlayers", 
    "spawn", 
    "teamBases", 
    "teamHealthBar", 
    "vehicleCount", 
    "vseHUDSettings", 
    "w2GTBattleController"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersLocator", 
    "skeletons.gui.battle_session.IDynamicControllersLocator"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator.appearanceCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator.battleField

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator.battleHints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator.battleNotifier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator.commendationsMessagesController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator.deathScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### gui.battle_control.controllers.repositories.DynamicControllersLocator.debug

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.repositories.DynamicControllersLocator.dogTags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator.dynSquads

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator.gameNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Social Features and Communication

### gui.battle_control.controllers.repositories.DynamicControllersLocator.getControllerByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator.maps

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.battle_control.controllers.repositories.DynamicControllersLocator.overrideSettingsController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### gui.battle_control.controllers.repositories.DynamicControllersLocator.perks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator.playerGameModeData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator.pointsOfInterest

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator.prebattleHighlightsController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator.prebattleSetup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator.progressTimer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Timers and Scheduling

### gui.battle_control.controllers.repositories.DynamicControllersLocator.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.battle_control.controllers.repositories.DynamicControllersLocator.radar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator.repair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator.respawn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator.shotsResultSound

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator.soundPlayers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator.spawn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator.teamBases

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator.teamHealthBar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.DynamicControllersLocator.vehicleCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.battle_control.controllers.repositories.DynamicControllersLocator.vseHUDSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### gui.battle_control.controllers.repositories.DynamicControllersLocator.w2GTBattleController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.DynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.EventAppearanceCacheController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_addListeners", 
    "_removeListeners", 
    "_updateSpawnList", 
    "collectPrerequisitesForEventBattle", 
    "startControl", 
    "stopControl", 
    "updateSpawnList"
  ], 
  "bases": [
    "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController"
  ]
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Events and Handlers

### gui.battle_control.controllers.repositories.EventAppearanceCacheController._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.EventAppearanceCacheController"
}

**Additional Topics:** Events and Handlers, Battle Logic, Vehicle Customization, Entities and Components

### gui.battle_control.controllers.repositories.EventAppearanceCacheController._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.EventAppearanceCacheController"
}

**Additional Topics:** Events and Handlers, Battle Logic, Vehicle Customization, Entities and Components

### gui.battle_control.controllers.repositories.EventAppearanceCacheController._updateSpawnList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spawnListData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.EventAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Events and Handlers

### gui.battle_control.controllers.repositories.EventAppearanceCacheController.collectPrerequisitesForEventBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (typeDescriptor, outfit, spaceID, isTurretDetached, damageState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.EventAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Vehicle Customization, Entities and Components

### gui.battle_control.controllers.repositories.EventAppearanceCacheController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.EventAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Events and Handlers

### gui.battle_control.controllers.repositories.EventAppearanceCacheController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.EventAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Events and Handlers

### gui.battle_control.controllers.repositories.EventAppearanceCacheController.updateSpawnList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.EventAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Events and Handlers

### gui.battle_control.controllers.repositories.EventControllerRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### gui.battle_control.controllers.repositories.EventControllerRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.EventControllerRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### gui.battle_control.controllers.repositories.IArenaController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getControllerID", 
    "getCtrlScope", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IArenaController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.IArenaController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IArenaController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.IArenaController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IArenaController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.IArenaController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IArenaController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.IArenaController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IDynamicControllersLocator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "appearanceCache", 
    "battleField", 
    "battleHints", 
    "battleNotifier", 
    "commendationsMessagesController", 
    "deathScreen", 
    "debug", 
    "dogTags", 
    "dynSquads", 
    "gameNotifications", 
    "getControllerByID", 
    "maps", 
    "missions", 
    "overrideSettingsController", 
    "pointsOfInterest", 
    "prebattleHighlightsController", 
    "prebattleSetup", 
    "progressTimer", 
    "progression", 
    "radar", 
    "repair", 
    "respawn", 
    "shotsResultSound", 
    "soundPlayers", 
    "spawn", 
    "teamBases", 
    "vehicleCount", 
    "vseHUDSettings", 
    "w2GTBattleController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.appearanceCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.battleField

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.battleHints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.battleNotifier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.commendationsMessagesController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.deathScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.debug

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.dogTags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.dynSquads

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.gameNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Social Features and Communication

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.getControllerByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.maps

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.overrideSettingsController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.pointsOfInterest

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.prebattleHighlightsController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.prebattleSetup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.progressTimer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Timers and Scheduling

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.radar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.repair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.respawn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.shotsResultSound

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.soundPlayers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.spawn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.teamBases

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.vehicleCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.vseHUDSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### gui.battle_control.controllers.repositories.IDynamicControllersLocator.w2GTBattleController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.IDynamicControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ISharedControllersLocator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "aimingSounds", 
    "ammo", 
    "anonymizerFakesCtrl", 
    "areaMarker", 
    "arenaBorder", 
    "arenaLoad", 
    "arenaPeriod", 
    "armorFlashlight", 
    "autoShootCtrl", 
    "battleSpamCtrl", 
    "calloutCtrl", 
    "chatCommands", 
    "crosshair", 
    "deathzones", 
    "drrScale", 
    "equipments", 
    "feedback", 
    "hitDirection", 
    "ingameHelp", 
    "killCamCtrl", 
    "mapZones", 
    "messages", 
    "optionalDevices", 
    "personalEfficiencyCtrl", 
    "prebattleSetups", 
    "privateStats", 
    "questProgress", 
    "spectator", 
    "spottingIndicatorsCtrl", 
    "vehiclePassenger", 
    "vehicleState", 
    "vehiclesTracking", 
    "viewPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ISharedControllersLocator.aimingSounds

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Entities and Components

### gui.battle_control.controllers.repositories.ISharedControllersLocator.ammo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ISharedControllersLocator.anonymizerFakesCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ISharedControllersLocator.areaMarker

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.repositories.ISharedControllersLocator.arenaBorder

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ISharedControllersLocator.arenaLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ISharedControllersLocator.arenaPeriod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ISharedControllersLocator.armorFlashlight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** User Interface, Armor and Protection, Battle Logic, Entities and Components

### gui.battle_control.controllers.repositories.ISharedControllersLocator.autoShootCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ISharedControllersLocator.battleSpamCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ISharedControllersLocator.calloutCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ISharedControllersLocator.chatCommands

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Social Features and Communication

### gui.battle_control.controllers.repositories.ISharedControllersLocator.crosshair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ISharedControllersLocator.deathzones

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### gui.battle_control.controllers.repositories.ISharedControllersLocator.drrScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ISharedControllersLocator.equipments

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ISharedControllersLocator.feedback

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ISharedControllersLocator.hitDirection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ISharedControllersLocator.ingameHelp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ISharedControllersLocator.killCamCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ISharedControllersLocator.mapZones

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### gui.battle_control.controllers.repositories.ISharedControllersLocator.messages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ISharedControllersLocator.optionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

### gui.battle_control.controllers.repositories.ISharedControllersLocator.personalEfficiencyCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ISharedControllersLocator.prebattleSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ISharedControllersLocator.privateStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ISharedControllersLocator.questProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.battle_control.controllers.repositories.ISharedControllersLocator.spectator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ISharedControllersLocator.spottingIndicatorsCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ISharedControllersLocator.vehiclePassenger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.battle_control.controllers.repositories.ISharedControllersLocator.vehicleState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.battle_control.controllers.repositories.ISharedControllersLocator.vehiclesTracking

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.battle_control.controllers.repositories.ISharedControllersLocator.viewPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.ISharedControllersLocator"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### gui.battle_control.controllers.repositories.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.repositories.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.MapsTrainingAppearanceCacheController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "updateSpawnList"
  ], 
  "bases": [
    "gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Vehicle Customization, Entities and Components

### gui.battle_control.controllers.repositories.MapsTrainingAppearanceCacheController.updateSpawnList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.MapsTrainingAppearanceCacheController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Vehicle Customization, Entities and Components

### gui.battle_control.controllers.repositories.MapsTrainingControllerRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.MapsTrainingControllerRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.MapsTrainingControllerRepository"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.PVEBaseControllerRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ClassicControllersRepository"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.PVEBaseControllerRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.PVEBaseControllerRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.PrebattleHighlightsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_PrebattleHighlightsController__end", 
    "_PrebattleHighlightsController__finishHighlights", 
    "_PrebattleHighlightsController__gameplayLogic", 
    "_PrebattleHighlightsController__isTooLateToStart", 
    "_PrebattleHighlightsController__lobbyCtx", 
    "_PrebattleHighlightsController__sessionProvider", 
    "_PrebattleHighlightsController__settingsCore", 
    "_PrebattleHighlightsController__skipPrebattleHighlights", 
    "_PrebattleHighlightsController__start", 
    "displayingHighlights", 
    "gameLogicObserver", 
    "getControllerID", 
    "getCtrlScope", 
    "getPBHSize", 
    "handleEscClose", 
    "invalidatePeriodInfo", 
    "meetsHistoricalCompliance", 
    "pbhWasShown", 
    "sequenceHandler", 
    "setWinnersStats", 
    "startControl", 
    "stopControl", 
    "vehicleAppearanceMover", 
    "vehiclesData", 
    "windowHandler", 
    "winnersStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaPeriodController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.PrebattleHighlightsController._PrebattleHighlightsController__end

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.PrebattleHighlightsController._PrebattleHighlightsController__finishHighlights

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.PrebattleHighlightsController._PrebattleHighlightsController__isTooLateToStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, sequenceLayerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.PrebattleHighlightsController._PrebattleHighlightsController__skipPrebattleHighlights

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.PrebattleHighlightsController._PrebattleHighlightsController__start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.displayingHighlights

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.gameLogicObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Events and Handlers

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.getPBHSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.handleEscClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.invalidatePeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Security and Validation

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.meetsHistoricalCompliance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.pbhWasShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.sequenceHandler

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.setWinnersStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, winners)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.vehicleAppearanceMover

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Entities and Components

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.vehiclesData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.windowHandler

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Events and Handlers

### gui.battle_control.controllers.repositories.PrebattleHighlightsController.winnersStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersLocator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "aimingSounds", 
    "ammo", 
    "anonymizerFakesCtrl", 
    "areaMarker", 
    "arenaBorder", 
    "arenaLoad", 
    "arenaPeriod", 
    "armorFlashlight", 
    "autoShootCtrl", 
    "battleSpamCtrl", 
    "calloutCtrl", 
    "chatCommands", 
    "crosshair", 
    "deathzones", 
    "drrScale", 
    "equipments", 
    "feedback", 
    "hitDirection", 
    "ingameHelp", 
    "killCamCtrl", 
    "mapZones", 
    "messages", 
    "optionalDevices", 
    "personalEfficiencyCtrl", 
    "prebattleSetups", 
    "privateStats", 
    "questProgress", 
    "spectator", 
    "spottingIndicatorsCtrl", 
    "vehiclePassenger", 
    "vehicleState", 
    "vehiclesTracking", 
    "viewPoints"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersLocator", 
    "skeletons.gui.battle_session.ISharedControllersLocator"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersLocator.aimingSounds

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Aiming and Accuracy, Sound and Audio, Battle Logic, Entities and Components

### gui.battle_control.controllers.repositories.SharedControllersLocator.ammo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersLocator.anonymizerFakesCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersLocator.areaMarker

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.repositories.SharedControllersLocator.arenaBorder

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersLocator.arenaLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersLocator.arenaPeriod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersLocator.armorFlashlight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** User Interface, Armor and Protection, Battle Logic, Entities and Components

### gui.battle_control.controllers.repositories.SharedControllersLocator.autoShootCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersLocator.battleSpamCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersLocator.calloutCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersLocator.chatCommands

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Social Features and Communication

### gui.battle_control.controllers.repositories.SharedControllersLocator.crosshair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersLocator.deathzones

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### gui.battle_control.controllers.repositories.SharedControllersLocator.drrScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersLocator.equipments

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersLocator.feedback

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersLocator.hitDirection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersLocator.ingameHelp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersLocator.killCamCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersLocator.mapZones

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Maps and Environment

### gui.battle_control.controllers.repositories.SharedControllersLocator.messages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersLocator.optionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

### gui.battle_control.controllers.repositories.SharedControllersLocator.personalEfficiencyCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersLocator.prebattleSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersLocator.privateStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersLocator.questProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.battle_control.controllers.repositories.SharedControllersLocator.spectator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersLocator.spottingIndicatorsCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersLocator.vehiclePassenger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.battle_control.controllers.repositories.SharedControllersLocator.vehicleState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.battle_control.controllers.repositories.SharedControllersLocator.vehiclesTracking

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.battle_control.controllers.repositories.SharedControllersLocator.viewPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersLocator"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### gui.battle_control.controllers.repositories.SharedControllersRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "create", 
    "getAreaMarkersController", 
    "getArenaBorderController", 
    "getChatCommandsController", 
    "getMessagesController", 
    "getOptionalDevicesController"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersRepository"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersRepository.getAreaMarkersController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.repositories.SharedControllersRepository.getArenaBorderController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersRepository.getChatCommandsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup, feedback, ammo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Social Features and Communication

### gui.battle_control.controllers.repositories.SharedControllersRepository.getMessagesController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.SharedControllersRepository.getOptionalDevicesController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.SharedControllersRepository"
}

### gui.battle_control.controllers.repositories.ShotsResultSoundController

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

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ShotsResultSoundController._ShotsResultSoundController__invalidateCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ShotsResultSoundController.getBestShotResultSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currBest, newSoundName, otherData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Damage and Destruction, Entities and Components

### gui.battle_control.controllers.repositories.ShotsResultSoundController.getBestSoundEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bestSound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Events and Handlers

### gui.battle_control.controllers.repositories.ShotsResultSoundController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ShotsResultSoundController.getVehicleHitResultSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enemyVehID, hitFlags, enemiesHitCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ShotsResultSoundController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.ShotsResultSoundController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.ShotsResultSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.StrongholdBattleSoundController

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

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Entities and Components

### gui.battle_control.controllers.repositories.StrongholdBattleSoundController._initializeSoundPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.StrongholdBattleSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Entities and Components

### gui.battle_control.controllers.repositories.StrongholdBattleSoundController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.StrongholdBattleSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Entities and Components

### gui.battle_control.controllers.repositories.StrongholdBattleSoundController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.StrongholdBattleSoundController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Clans and Team Play, Entities and Components

### gui.battle_control.controllers.repositories.StrongholdControllerRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ClassicControllersRepository"
  ]
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.StrongholdControllerRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories.StrongholdControllerRepository"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, User Interface

### gui.battle_control.controllers.repositories._ControllersLocator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_repository", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories._ControllersLocator.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories._ControllersLocator"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### gui.battle_control.controllers.repositories._ControllersRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ctrls", 
    "addArenaController", 
    "addArenaViewController", 
    "addController", 
    "addViewController", 
    "create", 
    "destroy", 
    "getController"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleControllersRepository"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories._ControllersRepository.addArenaController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories._ControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories._ControllersRepository.addArenaViewController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories._ControllersRepository"
}

**Additional Topics:** Battle Logic, User Interface, Entities and Components

### gui.battle_control.controllers.repositories._ControllersRepository.addController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories._ControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories._ControllersRepository.addViewController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories._ControllersRepository"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### gui.battle_control.controllers.repositories._ControllersRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories._ControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories._ControllersRepository.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories._ControllersRepository"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### gui.battle_control.controllers.repositories._ControllersRepository.getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories._ControllersRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories._EmptyRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "addController", 
    "create", 
    "destroy", 
    "getController"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleControllersRepository"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories._EmptyRepository.addController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories._EmptyRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories._EmptyRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories._EmptyRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories._EmptyRepository.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories._EmptyRepository"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, User Interface

### gui.battle_control.controllers.repositories._EmptyRepository.getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.repositories._EmptyRepository"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.repositories.getBattleCtrlName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctrlID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.guiType

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

16

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.repositories.registerBattleControllerRepo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, repoCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

## Relationships

- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.battle_field_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories._ControllersLocator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.repositories._ControllersLocator - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories._ControllersLocator.destroy (Runtime class dictionary)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.spectator_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.prebattleSetups (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.arenaPeriod (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.armorFlashlight (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.feedback (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.vehicleState (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.vehiclesTracking (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.mapZones (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.calloutCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.arenaBorder (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.aimingSounds (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.questProgress (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.personalEfficiencyCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.privateStats (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.arenaLoad (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.deathzones (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.viewPoints (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.drrScale (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.battleSpamCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.hitDirection (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.equipments (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.spottingIndicatorsCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.chatCommands (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.optionalDevices (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.killCamCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.autoShootCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.vehiclePassenger (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.messages (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.areaMarker (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.ingameHelp (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.crosshair (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.spectator (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.anonymizerFakesCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.ISharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.ISharedControllersLocator.ammo (Runtime property descriptor)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.period_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.arena_border_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.map_zones_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **INHERITS** -> gui.battle_control.controllers.repositories._ControllersLocator (Runtime class __bases__)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **INHERITS** -> skeletons.gui.battle_session.IDynamicControllersLocator (Runtime class __bases__)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.spawn (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.repair (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.soundPlayers (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.dynSquads (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.appearanceCache (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.radar (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.gameNotifications (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.pointsOfInterest (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.overrideSettingsController (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.playerGameModeData (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.w2GTBattleController (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.maps (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.dogTags (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.battleNotifier (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.battleHints (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.vseHUDSettings (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.shotsResultSound (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.commendationsMessagesController (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.getControllerByID (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.vehicleCount (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.prebattleSetup (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.teamBases (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.battleField (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.missions (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.progression (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.deathScreen (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.respawn (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.prebattleHighlightsController (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.perks (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.progressTimer (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.debug (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.DynamicControllersLocator.teamHealthBar (Runtime property descriptor)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.points_of_interest_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.feedback_adaptor (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.perk_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.callout_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.kill_cam_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.anonymizer_fakes_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories.SharedControllersRepository - **INHERITS** -> gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- gui.battle_control.controllers.repositories.SharedControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.SharedControllersRepository.getOptionalDevicesController (Runtime class dictionary)
- gui.battle_control.controllers.repositories.SharedControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.SharedControllersRepository.getChatCommandsController (Runtime class dictionary)
- gui.battle_control.controllers.repositories.SharedControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.SharedControllersRepository.create (Runtime class dictionary)
- gui.battle_control.controllers.repositories.SharedControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.SharedControllersRepository.getArenaBorderController (Runtime class dictionary)
- gui.battle_control.controllers.repositories.SharedControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.SharedControllersRepository.getAreaMarkersController (Runtime class dictionary)
- gui.battle_control.controllers.repositories.SharedControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.SharedControllersRepository.getMessagesController (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ShotsResultSoundController - **INHERITS** -> skeletons.gui.sounds.IShotsResultSoundController (Runtime class __bases__)
- gui.battle_control.controllers.repositories.ShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.ShotsResultSoundController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.ShotsResultSoundController.getBestShotResultSound (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.ShotsResultSoundController.getBestSoundEventName (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.ShotsResultSoundController._ShotsResultSoundController__invalidateCurrentVehicle (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.ShotsResultSoundController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.ShotsResultSoundController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ShotsResultSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.ShotsResultSoundController.getVehicleHitResultSound (Runtime class dictionary)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.vehicle_state_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.prefab_effects_availability_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories.PVEBaseControllerRepository - **INHERITS** -> gui.battle_control.controllers.repositories.ClassicControllersRepository (Runtime class __bases__)
- gui.battle_control.controllers.repositories.PVEBaseControllerRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.PVEBaseControllerRepository.create (Runtime class dictionary)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.debug_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.deathzones_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.commendations_messages_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **INHERITS** -> gui.battle_control.controllers.repositories._ControllersLocator (Runtime class __bases__)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **INHERITS** -> skeletons.gui.battle_session.ISharedControllersLocator (Runtime class __bases__)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.prebattleSetups (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.arenaPeriod (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.armorFlashlight (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.feedback (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.vehicleState (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.vehiclesTracking (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.mapZones (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.calloutCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.arenaBorder (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.aimingSounds (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.questProgress (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.personalEfficiencyCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.privateStats (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.arenaLoad (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.deathzones (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.viewPoints (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.drrScale (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.battleSpamCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.hitDirection (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.equipments (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.spottingIndicatorsCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.chatCommands (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.optionalDevices (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.killCamCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.autoShootCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.vehiclePassenger (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.messages (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.areaMarker (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.ingameHelp (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.crosshair (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.spectator (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.anonymizerFakesCtrl (Runtime property descriptor)
- gui.battle_control.controllers.repositories.SharedControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.SharedControllersLocator.ammo (Runtime property descriptor)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IAppearanceCacheController (Runtime class __bases__)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._removeListeners (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.updateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._setCacheAppearanceFunc (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._addListeners (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._onPlayerGroupsUpdated (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._precache (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._cachePlayerGroupVehicles (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.reloadAppearance (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.arenaLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.getAppearance (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._cacheAllVehicles (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.DefaultAppearanceCacheController._DefaultAppearanceCacheController__cacheVehicle (Runtime class dictionary)
- gui.battle_control.controllers.repositories.DefaultAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.DefaultAppearanceCacheController.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.repositories._EmptyRepository - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleControllersRepository (Runtime class __bases__)
- gui.battle_control.controllers.repositories._EmptyRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories._EmptyRepository.getController (Runtime class dictionary)
- gui.battle_control.controllers.repositories._EmptyRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories._EmptyRepository.addController (Runtime class dictionary)
- gui.battle_control.controllers.repositories._EmptyRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories._EmptyRepository.destroy (Runtime class dictionary)
- gui.battle_control.controllers.repositories._EmptyRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories._EmptyRepository.create (Runtime class dictionary)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.hit_direction_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses - **INHERITS** -> gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses.create (Runtime class dictionary)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.game_restrictions_msgs_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.view_points_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.repositories.ClassicControllersRepository - **INHERITS** -> gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses (Runtime class __bases__)
- gui.battle_control.controllers.repositories.ClassicControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.ClassicControllersRepository._getAppearanceCacheController (Runtime class dictionary)
- gui.battle_control.controllers.repositories.ClassicControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.ClassicControllersRepository.create (Runtime class dictionary)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.interfaces (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.battle_notifier_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.vse_hud_settings_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.vehicles_tracking (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.spam_protection.battle_spam_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.default_maps_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories.BattleSessionSetup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.repositories.BattleSessionSetup - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.BattleSessionSetup.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.repositories.BattleSessionSetup - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.BattleSessionSetup.arenaEntity (Runtime property descriptor)
- gui.battle_control.controllers.repositories.BattleSessionSetup - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.BattleSessionSetup.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.repositories.BattleSessionSetup - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.BattleSessionSetup.clear (Runtime class dictionary)
- gui.battle_control.controllers.repositories.BattleSessionSetup - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.BattleSessionSetup.battleCtx (Runtime property descriptor)
- gui.battle_control.controllers.repositories.BattleSessionSetup - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.BattleSessionSetup.arenaDP (Runtime property descriptor)
- gui.battle_control.controllers.repositories.BattleSessionSetup - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.BattleSessionSetup.isReplayRecording (Runtime property descriptor)
- gui.battle_control.controllers.repositories.BattleSessionSetup - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.BattleSessionSetup.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.BattleSessionSetup - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.BattleSessionSetup.registerArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.aiming_sounds_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.consumables (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.chat_cmd_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.team_bases_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories.EventAppearanceCacheController - **INHERITS** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController (Runtime class __bases__)
- gui.battle_control.controllers.repositories.EventAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.EventAppearanceCacheController.updateSpawnList (Runtime class dictionary)
- gui.battle_control.controllers.repositories.EventAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.EventAppearanceCacheController._updateSpawnList (Runtime class dictionary)
- gui.battle_control.controllers.repositories.EventAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.EventAppearanceCacheController._removeListeners (Runtime class dictionary)
- gui.battle_control.controllers.repositories.EventAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.EventAppearanceCacheController._addListeners (Runtime class dictionary)
- gui.battle_control.controllers.repositories.EventAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.EventAppearanceCacheController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.EventAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.EventAppearanceCacheController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.EventAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.EventAppearanceCacheController.collectPrerequisitesForEventBattle (Runtime class dictionary)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.drr_scale_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.repositories._ControllersRepository - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleControllersRepository (Runtime class __bases__)
- gui.battle_control.controllers.repositories._ControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories._ControllersRepository.addArenaViewController (Runtime class dictionary)
- gui.battle_control.controllers.repositories._ControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories._ControllersRepository.addArenaController (Runtime class dictionary)
- gui.battle_control.controllers.repositories._ControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories._ControllersRepository.create (Runtime class dictionary)
- gui.battle_control.controllers.repositories._ControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories._ControllersRepository.addViewController (Runtime class dictionary)
- gui.battle_control.controllers.repositories._ControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories._ControllersRepository.destroy (Runtime class dictionary)
- gui.battle_control.controllers.repositories._ControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories._ControllersRepository.addController (Runtime class dictionary)
- gui.battle_control.controllers.repositories._ControllersRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories._ControllersRepository.getController (Runtime class dictionary)
- gui.battle_control.controllers.repositories.MapsTrainingControllerRepository - **INHERITS** -> gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses (Runtime class __bases__)
- gui.battle_control.controllers.repositories.MapsTrainingControllerRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.MapsTrainingControllerRepository.create (Runtime class dictionary)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.team_health_bar_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.spotting_indicators_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaPeriodController (Runtime class __bases__)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **INHERITS** -> gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.PrebattleHighlightsController.winnersStats (Runtime property descriptor)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.PrebattleHighlightsController.windowHandler (Runtime property descriptor)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.PrebattleHighlightsController.handleEscClose (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.PrebattleHighlightsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.PrebattleHighlightsController.displayingHighlights (Runtime property descriptor)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.PrebattleHighlightsController._PrebattleHighlightsController__start (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.PrebattleHighlightsController.getPBHSize (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.PrebattleHighlightsController._PrebattleHighlightsController__skipPrebattleHighlights (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.PrebattleHighlightsController.pbhWasShown (Runtime property descriptor)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.PrebattleHighlightsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.PrebattleHighlightsController.setWinnersStats (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.PrebattleHighlightsController.gameLogicObserver (Runtime property descriptor)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.PrebattleHighlightsController.meetsHistoricalCompliance (Runtime property descriptor)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.PrebattleHighlightsController.invalidatePeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.PrebattleHighlightsController._PrebattleHighlightsController__finishHighlights (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.PrebattleHighlightsController.sequenceHandler (Runtime property descriptor)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.PrebattleHighlightsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.PrebattleHighlightsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.PrebattleHighlightsController.vehicleAppearanceMover (Runtime property descriptor)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.PrebattleHighlightsController.vehiclesData (Runtime property descriptor)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.PrebattleHighlightsController._PrebattleHighlightsController__isTooLateToStart (Runtime class dictionary)
- gui.battle_control.controllers.repositories.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.PrebattleHighlightsController._PrebattleHighlightsController__end (Runtime class dictionary)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.avatar_stats_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.ingame_help_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.prebattle_setups_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.msgs_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.personal_efficiency_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.battle_hints.controller (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.arena_load_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories.MapsTrainingAppearanceCacheController - **INHERITS** -> gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl.EventAppearanceCacheController (Runtime class __bases__)
- gui.battle_control.controllers.repositories.MapsTrainingAppearanceCacheController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.MapsTrainingAppearanceCacheController.updateSpawnList (Runtime class dictionary)
- gui.battle_control.controllers.repositories.StrongholdBattleSoundController - **INHERITS** -> gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController (Runtime class __bases__)
- gui.battle_control.controllers.repositories.StrongholdBattleSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.StrongholdBattleSoundController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.StrongholdBattleSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.StrongholdBattleSoundController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.StrongholdBattleSoundController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.StrongholdBattleSoundController._initializeSoundPlayers (Runtime class dictionary)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.dyn_squad_functional (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.dog_tags_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.game_messages_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.w2gt.w2gt_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.repositories - **IMPORTS** -> gui.battle_control.controllers.vehicle_passenger (Runtime module namespace reference)
- gui.battle_control.controllers.repositories.StrongholdControllerRepository - **INHERITS** -> gui.battle_control.controllers.repositories.ClassicControllersRepository (Runtime class __bases__)
- gui.battle_control.controllers.repositories.StrongholdControllerRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.StrongholdControllerRepository.create (Runtime class dictionary)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.spawn (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.repair (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.soundPlayers (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.dynSquads (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.commendationsMessagesController (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.appearanceCache (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.radar (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.gameNotifications (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.getControllerByID (Runtime class dictionary)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.overrideSettingsController (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.pointsOfInterest (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.vehicleCount (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.prebattleSetup (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.teamBases (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.battleField (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.missions (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.progression (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.deathScreen (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.respawn (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.prebattleHighlightsController (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.w2GTBattleController (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.maps (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.vseHUDSettings (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.progressTimer (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.dogTags (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.debug (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.battleNotifier (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.shotsResultSound (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IDynamicControllersLocator - **DECLARES_PROPERTY** -> gui.battle_control.controllers.repositories.IDynamicControllersLocator.battleHints (Runtime property descriptor)
- gui.battle_control.controllers.repositories.IArenaController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.repositories.IArenaController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.IArenaController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.IArenaController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.IArenaController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.repositories.IArenaController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.IArenaController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.repositories.IArenaController - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.IArenaController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.repositories.AutoShootControllerFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.repositories.AutoShootControllerFactory - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.AutoShootControllerFactory.createAutoShootController (Runtime class dictionary)
- gui.battle_control.controllers.repositories.EventControllerRepository - **INHERITS** -> gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses (Runtime class __bases__)
- gui.battle_control.controllers.repositories.EventControllerRepository - **DECLARES_METHOD** -> gui.battle_control.controllers.repositories.EventControllerRepository.create (Runtime class dictionary)