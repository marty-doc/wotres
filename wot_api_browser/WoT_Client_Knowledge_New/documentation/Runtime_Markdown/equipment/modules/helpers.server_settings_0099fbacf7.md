# helpers.server_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.server_settings
- **Objects:** 350
- **Updated:** 2026-12-02 11:18:20

## Objects

### helpers.server_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/server_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 145, 
  "attribute_names": [
    "Achievements20GeneralConfig", 
    "BATTLE_NOTIFIER_CONFIG", 
    "BATTLE_PASS_CONFIG_NAME", 
    "BONUS_CAPS", 
    "BattleModifiers", 
    "BattleParams", 
    "BattlePassConfig", 
    "BattleRoyaleConfig", 
    "BonusCapsConst", 
    "ChallengesConfig", 
    "ClansConfig", 
    "ClientReqStrategy", 
    "CollectionsConfig", 
    "CollectorVehicleConsts", 
    "Configs", 
    "DAILY_QUESTS_CONFIG", 
    "DOG_TAGS_CONFIG", 
    "EasyTankEquipConfig", 
    "EpicGameConfig", 
    "Event", 
    "FEATURE_BY_GROUP_ID", 
    "GUI_SETTINGS", 
    "GiftEventConfig", 
    "GiftEventID", 
    "GiftEventState", 
    "GiftSystemConfig", 
    "IngameTournamentType", 
    "LOG_DEBUG", 
    "LOG_NOTE", 
    "LOOTBOX_SYSTEM_CONFIG", 
    "LiveOpsWebEventsConfig", 
    "LootBoxSystemEventConfig", 
    "LootBoxesTooltipConfig", 
    "LuiRuleTypes", 
    "MAGNETIC_AUTO_AIM_CONFIG", 
    "MISC_GUI_SETTINGS", 
    "ModifiersContext", 
    "OPTIONAL_DEVICES_USAGE_CONFIG", 
    "PETS_SYSTEM_CONFIG", 
    "PLAYER_SUBSCRIPTIONS_CONFIG", 
    "PM_SWITCHES", 
    "PREBATTLE_TYPE_TO_UNIT_ASSEMBLER", 
    "PeripheryRoutingConfig", 
    "PersonalReservesConfig", 
    "PetBonusConfig", 
    "PetConfig", 
    "PetEventConfig", 
    "PetGeneralConfig", 
    "PetPromoConfig", 
    "PetSynergyConfig", 
    "PetSystemServerSettings", 
    "PlayLimitsConfig", 
    "PreModerationConfig", 
    "PremiumConfigs", 
    "PrestigeConfig", 
    "PrestigeMilestonesConfig", 
    "ROLESLOT_FEATURE", 
    "RankedBattlesConfig", 
    "ReferralProgramConfig", 
    "ReprInjector", 
    "RoamingSettings", 
    "SM_TYPE", 
    "SYSTEM_MESSAGES", 
    "SeniorityAwardsConfig", 
    "ServerSettings", 
    "SoftException", 
    "SwitchState", 
    "SystemMessages", 
    "TELECOM_RENTALS_CONFIG", 
    "TOURNAMENT_CONFIG", 
    "TRADE_IN_CONFIG_NAME", 
    "UNIT_ASSEMBLER_IMPL_TO_CONFIG", 
    "VehiclePostProgressionConfig", 
    "WinbackConfig", 
    "_ABFeatureTestConfig", 
    "_AdvancedAchievementsConfig", 
    "_BattleMattersConfig", 
    "_BlueprintsConfig", 
    "_BlueprintsConvertSaleConfig", 
    "_BwHallOfFame", 
    "_BwProductCatalog", 
    "_BwShop", 
    "_CLAN_EMBLEMS_SIZE_MAPPING", 
    "_ClanProfile", 
    "_ESportCurrentSeason", 
    "_EULA", 
    "_EpicMetaGameConfig", 
    "_EventBattlesConfig", 
    "_ExchangeRatesConfig", 
    "_FileServerSettings", 
    "_FrontlineSettings", 
    "_IngameTournamentConfig", 
    "_IngameTournamentConfigByTournamentType", 
    "_IngameTournamentShopConfig", 
    "_IngameTournamentShowmatchConfig", 
    "_LimitedUIConfig", 
    "_LootBoxSystemConfig", 
    "_MapboxConfig", 
    "_PreBattleHighlightsConfig", 
    "_ProgressiveReward", 
    "_ReactiveCommunicationConfig", 
    "_RegionalSettings", 
    "_ServerInfo", 
    "_SpgRedesignFeatures", 
    "_SquadPremiumBonus", 
    "_SteamShadeConfig", 
    "_StrongholdSettings", 
    "_TelecomConfig", 
    "_TournamentSettings", 
    "_UILogging", 
    "_UnitAssemblerConfig", 
    "_W2GTConfig", 
    "_Wgcg", 
    "_Wgnp", 
    "_crystalRewardConfigSection", 
    "_crystalRewardInfo", 
    "_crystalRewardsConfig", 
    "_logger", 
    "absolute_import", 
    "chain", 
    "constants", 
    "copy", 
    "functools", 
    "getSchemaManager", 
    "listvalues", 
    "logging", 
    "makeTupleByDict", 
    "namedtuple", 
    "pet_constants", 
    "post_progression_common", 
    "serverSettingsChangeListener", 
    "settingsBlock", 
    "time_utils", 
    "typing", 
    "unicode", 
    "updateDict", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.BONUS_CAPS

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

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.BONUS_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.BONUS_CAPS"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.BONUS_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.BONUS_CAPS"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.BONUS_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.BONUS_CAPS"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.BONUS_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.BONUS_CAPS"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.BONUS_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.BONUS_CAPS"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ChallengesConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "challengesConfigs", 
    "challengesIDs", 
    "enabledChallengesIDs", 
    "getChallengeConfig", 
    "isEnabled", 
    "specialChallengesIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ChallengesConfig.challengesConfigs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ChallengesConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ChallengesConfig.challengesIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ChallengesConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ChallengesConfig.enabledChallengesIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ChallengesConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ChallengesConfig.getChallengeConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ChallengesConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ChallengesConfig.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ChallengesConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ChallengesConfig.specialChallengesIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ChallengesConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.GiftEventState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "DISABLED", 
    "ENABLED", 
    "SUSPENDED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.IngameTournamentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "OLS", 
    "WCI", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.IngameTournamentType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.IngameTournamentType"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.LOG_NOTE

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.LiveOpsWebEventsConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings.LiveOpsWebEventsConfig"
  ]
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Events and Handlers, XML and Game Configuration

### helpers.server_settings.LiveOpsWebEventsConfig.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.LiveOpsWebEventsConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Events and Handlers, XML and Game Configuration

### helpers.server_settings.LiveOpsWebEventsConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.LiveOpsWebEventsConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Events and Handlers, XML and Game Configuration

### helpers.server_settings.LiveOpsWebEventsConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.LiveOpsWebEventsConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Events and Handlers, XML and Game Configuration

### helpers.server_settings.LuiRuleTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "COMMON", 
    "NOVICE", 
    "PERMANENT", 
    "VERSIONED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.OPTIONAL_DEVICES_USAGE_CONFIG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

optional_devices_usage_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.PetBonusConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getBonusById", 
    "getBonusResources", 
    "getBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.PetBonusConfig.getBonusById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.PetBonusConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.PetBonusConfig.getBonusResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.PetBonusConfig"
}

**Additional Topics:** Resources and Configuration

### helpers.server_settings.PetBonusConfig.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.PetBonusConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ROLESLOT_FEATURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

roleSlot

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.RankedBattlesConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings.RankedBattlesConfig"
  ]
}

**Additional Topics:** Resources and Configuration, Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### helpers.server_settings.RankedBattlesConfig.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.RankedBattlesConfig"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### helpers.server_settings.RankedBattlesConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.RankedBattlesConfig"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### helpers.server_settings.RankedBattlesConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.RankedBattlesConfig"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### helpers.server_settings.SYSTEM_MESSAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1494, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_EQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_EQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_AND_REEQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_REEQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_REEQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_SPACE", 
    "BUY_AND_REEQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_REEQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_REEQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_FREE_VEHICLE_LIMIT_ERROR", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_CREDITS", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_GOLD", 
    "BUY_TANKMEN_BERTHS_SERVER_ERROR", 
    "BUY_TANKMEN_BERTHS_SUCCESS", 
    "BUY_TANKMEN_BERTHS_WALLET_NOT_AVAILABLE", 
    "BUY_VEHICLE_SLOT_ERROR", 
    "BUY_VEHICLE_SLOT_ERROR2", 
    "CHALLENGES_ACTIVATE_SERVERERROR", 
    "CHALLENGES_ACTIVATE_SUCCESS_TEXT", 
    "CHALLENGES_ACTIVATE_SUCCESS_TITLE", 
    "CHALLENGES_CHALLENGEEND_BUTTON", 
    "CHALLENGES_CHALLENGEEND_TEXT", 
    "CHALLENGES_CHALLENGEEND_TITLE", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_HEADER", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_TEXT", 
    "CHALLENGES_FORMATTER_SPENT_CREDITS", 
    "CHALLENGES_FORMATTER_SPENT_CRYSTAL", 
    "CHALLENGES_FORMATTER_SPENT_GOLD", 
    "CHALLENGES_RESTART_FREE_TEXT", 
    "CHALLENGES_RESTART_FREE_TITLE", 
    "CHALLENGES_RESTART_PAID_TITLE", 
    "CHALLENGES_RESTART_SERVERERROR", 
    "CHALLENGES_SERVERERROR_COOLDOWN", 
    "CHALLENGES_SURRENDER_SERVERERROR", 
    "CHALLENGES_SURRENDER_SUCCESS_TEXT", 
    "CHANGE_TANKMAN_ROLE_FORBIDDEN", 
    "CHANGE_TANKMAN_ROLE_INVALID_ROLE", 
    "CHANGE_TANKMAN_ROLE_INVALID_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_CREDITS", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_GOLD", 
    "CHANGE_TANKMAN_ROLE_NO_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_SERVER_ERROR", 
    "CHANGE_TANKMAN_ROLE_SLOT_IS_TAKEN", 
    "CHANGE_TANKMAN_ROLE_WALLET_NOT_AVAILABLE", 
    "CHARGE_CREDITS_ERROR", 
    "CHARGE_CREDITS_ERROR_CREDITS", 
    "CHARGE_CREDITS_ERROR_GOLD", 
    "CHARGE_INVENTORY_ERROR", 
    "CHARGE_MONEY_SPENT", 
    "CHARGE_SERVER_ERROR", 
    "CHARGE_SERVER_ERROR_SAVE", 
    "CHARGE_SUCCESS", 
    "CHARGE_SUCCESS_SAVE", 
    "CHECKOUT_ERROR", 
    "CLANS_ISCLANPROFILEDISABLED", 
    "CLANS_NOTIFICATIONS_ACCEPT", 
    "CLANS_NOTIFICATIONS_ALREADYINVITESENT", 
    "CLANS_NOTIFICATIONS_DECLINE", 
    "CLANS_NOTIFICATIONS_FROM", 
    "CLANS_NOTIFICATIONS_INFO", 
    "CLANS_NOTIFICATIONS_INVITE", 
    "CLANS_NOTIFICATIONS_INVITEACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITEDECLINED", 
    "CLANS_NOTIFICATIONS_INVITES", 
    "CLANS_NOTIFICATIONS_INVITESENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESENT", 
    "CLANS_NOTIFICATIONS_INVITESSENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESSENT", 
    "CLANS_NOTIFICATIONS_INVITES_TURNOFF", 
    "CLANS_NOTIFICATIONS_INVITES_WATCHINVITES", 
    "CLANS_NOTIFICATIONS_INVITE_ACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITE_DECLINED", 
    "CLANS_NOTIFICATIONS_INVITE_EXPIRED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPACCEPTED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPDECLINED", 
    "CLANS_NOTIFICATIONS_REQUEST", 
    "CLANS_NOTIFICATIONS_REQUESTS", 
    "CLANS_NOTIFICATIONS_REQUESTSENT", 
    "CLANS_NOTIFICATIONS_REQUESTS_WATCHREQUESTS", 
    "CLANS_NOTIFICATIONS_REQUEST_ACCEPTED", 
    "CLANS_NOTIFICATIONS_REQUEST_DECLINED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_ALREADY_INVITED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_COOLDOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_UNKNOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_BANNED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_IN_CLAN_ALREADY", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_NOT_IN_CLAN", 
    "CLANS_REQUEST_ERRORS_APPLICATION_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_APPLICATION_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_BAD_REQUEST", 
    "CLANS_REQUEST_ERRORS_CANT_SEND_INVITES", 
    "CLANS_REQUEST_ERRORS_CLAN_CONSCRIPTION_CLOSED", 
    "CLANS_REQUEST_ERRORS_CLAN_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_CLAN_HAS_NOT_FREE_SPACE", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_DISBANDED", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_FULL", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_DEFAULT", 
    "CLANS_REQUEST_ERRORS_EXPORTER_ERROR_WAS_OCCURRED", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN_ACCOUNT_TYPE", 
    "CLANS_REQUEST_ERRORS_GLOBAL_MAP_ERROR_WAS_OCCURRED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.SYSTEM_MESSAGES.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.SYSTEM_MESSAGES"
}

**Additional Topics:** Client-Server Communication, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, extra, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.SYSTEM_MESSAGES"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Platform and System Integration, Resources and Configuration

### helpers.server_settings.SYSTEM_MESSAGES.getWalletStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.SYSTEM_MESSAGES"
}

**Additional Topics:** Client-Server Communication, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.SYSTEM_MESSAGES.prebattle_request_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.SYSTEM_MESSAGES"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Missions and Objectives, Platform and System Integration

### helpers.server_settings.SYSTEM_MESSAGES.unit_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.SYSTEM_MESSAGES"
}

**Additional Topics:** Client-Server Communication, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.SYSTEM_MESSAGES.unit_notification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.SYSTEM_MESSAGES"
}

**Additional Topics:** Client-Server Communication, Platform and System Integration, Resources and Configuration, Social Features and Communication

### helpers.server_settings.SYSTEM_MESSAGES.unit_notification_divisiontype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.SYSTEM_MESSAGES"
}

**Additional Topics:** Client-Server Communication, Platform and System Integration, Resources and Configuration, Social Features and Communication

### helpers.server_settings.SYSTEM_MESSAGES.unit_warnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.SYSTEM_MESSAGES"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Platform and System Integration, Resources and Configuration

### helpers.server_settings.SYSTEM_MESSAGES.unitbrowser_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.SYSTEM_MESSAGES"
}

**Additional Topics:** Client-Server Communication, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.SeniorityAwardsConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "asDict", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings.SeniorityAwardsConfig"
  ]
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.SeniorityAwardsConfig.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.SeniorityAwardsConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.SeniorityAwardsConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.SeniorityAwardsConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 201, 
  "attribute_names": [
    "_ServerSettings__getGlobalSetting", 
    "_ServerSettings__updateABFeatureTestConfig", 
    "_ServerSettings__updateAdvancedAchievementsConfig", 
    "_ServerSettings__updateBattleMatters", 
    "_ServerSettings__updateBattleRoyale", 
    "_ServerSettings__updateBlueprints", 
    "_ServerSettings__updateBlueprintsConvertSaleConfig", 
    "_ServerSettings__updateClanProfile", 
    "_ServerSettings__updateCollectionsConfig", 
    "_ServerSettings__updateEULA", 
    "_ServerSettings__updateEasyTankEquipConfig", 
    "_ServerSettings__updateEpic", 
    "_ServerSettings__updateEventBattles", 
    "_ServerSettings__updateExchangeRates", 
    "_ServerSettings__updateGiftSystemConfig", 
    "_ServerSettings__updateIngameTournamentConfig", 
    "_ServerSettings__updateLimitedUIConfig", 
    "_ServerSettings__updateLiveOpsWebEventsConfig", 
    "_ServerSettings__updateLootBoxSystemConfig", 
    "_ServerSettings__updateLootBoxesTooltipConfig", 
    "_ServerSettings__updateMapbox", 
    "_ServerSettings__updatePeripheryRoutingConfig", 
    "_ServerSettings__updatePersonalReserves", 
    "_ServerSettings__updatePlayLimitsConfig", 
    "_ServerSettings__updatePreBattleHighlightsConfig", 
    "_ServerSettings__updatePreModerationConfig", 
    "_ServerSettings__updatePrestigeMilestonesConfig", 
    "_ServerSettings__updateProgressiveReward", 
    "_ServerSettings__updateRanked", 
    "_ServerSettings__updateReactiveCommunicationConfig", 
    "_ServerSettings__updateReferralProgramConfig", 
    "_ServerSettings__updateSeniorityAwards", 
    "_ServerSettings__updateShop", 
    "_ServerSettings__updateSquadBonus", 
    "_ServerSettings__updateSteamShadeConfig", 
    "_ServerSettings__updateTournamentsConfig", 
    "_ServerSettings__updateUILogging", 
    "_ServerSettings__updateUnitAssemblerConfig", 
    "_ServerSettings__updateVehiclePostProgressionConfig", 
    "_ServerSettings__updateW2GTConfig", 
    "_ServerSettings__updateWgcg", 
    "_ServerSettings__updateWgnp", 
    "_ServerSettings__updateWinbackConfig", 
    "abFeatureTestConfig", 
    "advancedAchievementsConfig", 
    "battleMattersConfig", 
    "battleRoyale", 
    "blueprintsConfig", 
    "bwHallOfFame", 
    "challengesConfig", 
    "clanProfile", 
    "clear", 
    "collectionsConfig", 
    "eSportCurrentSeason", 
    "elenUpdateInterval", 
    "epicBattles", 
    "epicMetaGame", 
    "eula", 
    "eventBattlesConfig", 
    "exchangeRates", 
    "fileServer", 
    "frontline", 
    "getAchievements20GeneralConfig", 
    "getActiveTestConfirmationConfig", 
    "getAdditionalBonusConfig", 
    "getBattlePassConfig", 
    "getBlueprintsConvertSaleConfig", 
    "getClansConfig", 
    "getConfigModel", 
    "getCrystalRewardConfig", 
    "getCustomizationQuestsConfig", 
    "getDailyQuestConfig", 
    "getDisabledPMOperations", 
    "getDisabledPersonalMissions", 
    "getDogTagsConfig", 
    "getEasyTankEquip", 
    "getHeroVehicles", 
    "getLootBoxConfig", 
    "getLootBoxSystemConfig", 
    "getLootBoxesTooltipConfig", 
    "getMagneticAutoAimConfig", 
    "getMarathonConfig", 
    "getMiscGUISettings", 
    "getOptionalDevicesUsageConfig", 
    "getPetSystemConfig", 
    "getPiggyBankConfig", 
    "getPreferredMapsConfig", 
    "getPremQuestsConfig", 
    "getPremiumCreditsBonus", 
    "getPremiumXPBonus", 
    "getProgressiveRewardConfig", 
    "getRandomBattleLevelsForDemonstrator", 
    "getRandomMapsForDemonstrator", 
    "getReactiveCommunicationConfig", 
    "getSeniorityAwardsConfig", 
    "getSettings", 
    "getSquadRestrictions", 
    "getTradeInConfig", 
    "giftSystemConfig", 
    "ingameTournamentConfig", 
    "isAnonymizerEnabled", 
    "isAutoSellCheckBoxEnabled", 
    "isBattleBoostersEnabled", 
    "isBattleNotifierEnabled", 
    "isBlueprintDataChangedInDiff", 
    "isChatEnabled", 
    "isCollectorVehicleEnabled", 
    "isCommandBattleEnabled", 
    "isCrewBooksPurchaseEnabled", 
    "isCrewBooksSaleEnabled", 
    "isCustomizationEnabled", 
    "isDogTagComponentUnlockingEnabled", 
    "isDogTagCustomizationScreenEnabled", 
    "isDogTagEnabled", 
    "isDogTagInBattleEnabled", 
    "isDogTagInPostBattleEnabled", 
    "isDogTagsBattleMarkerEnabled", 
    "isElenEnabled", 
    "isEpicBattleEnabled", 
    "isEpicRandomAchievementsEnabled", 
    "isEpicRandomEnabled", 
    "isEpicRandomMarkOfMasteryEnabled", 
    "isEpicRandomMarksOnGunEnabled", 
    "isFieldPostEnabled", 
    "isGlobalMapEnabled", 
    "isHangarGeneralChatEnabled", 
    "isHofEnabled", 
    "isJunkCrewConversionEnabled", 
    "isLeaguesEnabled", 
    "isLegacyModeSelectorEnabled", 
    "isLinkWithHoFEnabled", 
    "isLootBoxEnabled", 
    "isLootBoxesEnabled", 
    "isManualEnabled", 
    "isMapsTrainingEnabled", 
    "isMentoringLicenseEnabled", 
    "isNationChangeEnabled", 
    "isOffersEnabled", 
    "isPMBattleProgressEnabled", 
    "isPersonalMissionsEnabled", 
    "isPhysicsSoundEnabled", 
    "isPlayerSubscriptionsEnabled", 
    "isPlayerSubscriptionsEntrypointHidden", 
    "isPreferredMapsEnabled", 
    "isPremiumInPostBattleEnabled", 
    "isPromoLoggingEnabled", 
    "isReferralProgramEnabled", 
    "isSandboxEnabled", 
    "isSessionStatsEnabled", 
    "isShopDataChangedInDiff", 
    "isSkillComponentsEnabled", 
    "isStorageEnabled", 
    "isStrongholdsEnabled", 
    "isTankmanRestoreEnabled", 
    "isTelecomRentalsEnabled", 
    "isTournamentEnabled", 
    "isTrainingBattleEnabled", 
    "isTrophyDevicesEnabled", 
    "isVehicleComparingEnabled", 
    "isVehicleRestoreEnabled", 
    "isWTREnabled", 
    "limitedUIConfig", 
    "liveOpsWebEventsConfig", 
    "lootBoxesTooltipConfig", 
    "mapbox", 
    "pbhConfig", 
    "peripheryRoutingConfig", 
    "personalReservesConfig", 
    "playLimitsConfig", 
    "preModerationConfig", 
    "prestigeConfig", 
    "prestigeMilestonesConfig", 
    "productCatalog", 
    "rankedBattles", 
    "recertificationFormState", 
    "referralProgramConfig", 
    "regionals", 
    "rewardBookId", 
    "roaming", 
    "set", 
    "shop", 
    "spgRedesignFeatures", 
    "squadPremiumBonus", 
    "steamShadeConfig", 
    "stronghold", 
    "telecomConfig", 
    "tournament", 
    "uiLogging", 
    "unitAssemblerConfig", 
    "update", 
    "vehiclePostProgression", 
    "w2gtConfig", 
    "wgcg", 
    "wgnp", 
    "winbackConfig", 
    "xppToConvert"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__getGlobalSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateABFeatureTestConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateAdvancedAchievementsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Progression and Economy, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateBattleMatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateBattleRoyale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateBlueprints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateBlueprintsConvertSaleConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateClanProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateCollectionsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateEULA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateEasyTankEquipConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Vehicles, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateEpic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateEventBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Events and Handlers

### helpers.server_settings.ServerSettings._ServerSettings__updateExchangeRates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateGiftSystemConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Platform and System Integration, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateIngameTournamentConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Clans and Team Play, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateLimitedUIConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateLiveOpsWebEventsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Events and Handlers, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateLootBoxSystemConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Platform and System Integration, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateLootBoxesTooltipConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateMapbox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updatePeripheryRoutingConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updatePersonalReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updatePlayLimitsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updatePreBattleHighlightsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updatePreModerationConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updatePrestigeMilestonesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateRanked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateReactiveCommunicationConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Social Features and Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateReferralProgramConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateSeniorityAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Store and Purchases, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateSquadBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sourceSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateSteamShadeConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateTournamentsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Clans and Team Play, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateUILogging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateUnitAssemblerConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateVehiclePostProgressionConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Progression and Economy, Vehicles

### helpers.server_settings.ServerSettings._ServerSettings__updateW2GTConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateWgcg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateWgnp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings._ServerSettings__updateWinbackConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.abFeatureTestConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.advancedAchievementsConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Progression and Economy, XML and Game Configuration

### helpers.server_settings.ServerSettings.battleMattersConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.battleRoyale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.blueprintsConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.bwHallOfFame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.challengesConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.clanProfile

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.collectionsConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.eSportCurrentSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.elenUpdateInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.epicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.epicMetaGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.eula

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.eventBattlesConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### helpers.server_settings.ServerSettings.exchangeRates

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.fileServer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.frontline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.getAchievements20GeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Progression and Economy, XML and Game Configuration

### helpers.server_settings.ServerSettings.getActiveTestConfirmationConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.getAdditionalBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.getBattlePassConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.getBlueprintsConvertSaleConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.getClansConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Clans and Team Play, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.getConfigModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.getCrystalRewardConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Progression and Economy, XML and Game Configuration

### helpers.server_settings.ServerSettings.getCustomizationQuestsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Vehicle Customization, Hangar and Garage

### helpers.server_settings.ServerSettings.getDailyQuestConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Missions and Objectives, XML and Game Configuration

### helpers.server_settings.ServerSettings.getDisabledPMOperations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.getDisabledPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Missions and Objectives, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.getDogTagsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.getEasyTankEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Vehicles, XML and Game Configuration

### helpers.server_settings.ServerSettings.getHeroVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Vehicles, XML and Game Configuration

### helpers.server_settings.ServerSettings.getLootBoxConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.getLootBoxSystemConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Platform and System Integration, XML and Game Configuration

### helpers.server_settings.ServerSettings.getLootBoxesTooltipConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.getMagneticAutoAimConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.getMarathonConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.getMiscGUISettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.getOptionalDevicesUsageConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration

### helpers.server_settings.ServerSettings.getPetSystemConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Platform and System Integration, XML and Game Configuration

### helpers.server_settings.ServerSettings.getPiggyBankConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.getPreferredMapsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.getPremQuestsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Missions and Objectives, XML and Game Configuration

### helpers.server_settings.ServerSettings.getPremiumCreditsBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Resources and Configuration, Store and Purchases

### helpers.server_settings.ServerSettings.getPremiumXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Store and Purchases, XML and Game Configuration

### helpers.server_settings.ServerSettings.getProgressiveRewardConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Progression and Economy, XML and Game Configuration

### helpers.server_settings.ServerSettings.getRandomBattleLevelsForDemonstrator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Matchmaker and Matchmaking, Resources and Configuration

### helpers.server_settings.ServerSettings.getRandomMapsForDemonstrator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.getReactiveCommunicationConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Social Features and Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.getSeniorityAwardsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.getSquadRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.getTradeInConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.giftSystemConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Platform and System Integration, XML and Game Configuration

### helpers.server_settings.ServerSettings.ingameTournamentConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Clans and Team Play, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.isAnonymizerEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isAutoSellCheckBoxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isBattleBoostersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

### helpers.server_settings.ServerSettings.isBattleNotifierEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isBlueprintDataChangedInDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isChatEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.isCollectorVehicleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Vehicles, XML and Game Configuration

### helpers.server_settings.ServerSettings.isCommandBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isCrewBooksPurchaseEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Resources and Configuration, Store and Purchases

### helpers.server_settings.ServerSettings.isCrewBooksSaleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Hangar and Garage, Resources and Configuration

### helpers.server_settings.ServerSettings.isDogTagComponentUnlockingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Resources and Configuration

### helpers.server_settings.ServerSettings.isDogTagCustomizationScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, User Interface, Hangar and Garage

### helpers.server_settings.ServerSettings.isDogTagEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isDogTagInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isDogTagInPostBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isDogTagsBattleMarkerEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Battle Interface and HUD, Resources and Configuration

### helpers.server_settings.ServerSettings.isElenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isEpicBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isEpicRandomAchievementsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isEpicRandomEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isEpicRandomMarkOfMasteryEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isEpicRandomMarksOnGunEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isFieldPostEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isGlobalMapEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isHangarGeneralChatEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Hangar and Garage, Resources and Configuration, Social Features and Communication

### helpers.server_settings.ServerSettings.isHofEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isJunkCrewConversionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isLeaguesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isLegacyModeSelectorEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isLinkWithHoFEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isLootBoxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isLootBoxesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isManualEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isMapsTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isMentoringLicenseEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isNationChangeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isOffersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Store and Purchases, XML and Game Configuration

### helpers.server_settings.ServerSettings.isPMBattleProgressEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isPersonalMissionsEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Missions and Objectives, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isPhysicsSoundEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Resources and Configuration, Vehicle Physics and Movement

### helpers.server_settings.ServerSettings.isPlayerSubscriptionsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isPlayerSubscriptionsEntrypointHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isPreferredMapsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isPremiumInPostBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Resources and Configuration, Store and Purchases

### helpers.server_settings.ServerSettings.isPromoLoggingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isReferralProgramEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isSandboxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isSessionStatsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isShopDataChangedInDiff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Store and Purchases, XML and Game Configuration

### helpers.server_settings.ServerSettings.isSkillComponentsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, User Interface

### helpers.server_settings.ServerSettings.isStorageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isStrongholdsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isTankmanRestoreEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Store and Purchases, Vehicles

### helpers.server_settings.ServerSettings.isTelecomRentalsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isTournamentEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isTrainingBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Resources and Configuration

### helpers.server_settings.ServerSettings.isTrophyDevicesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.isVehicleComparingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Vehicles, XML and Game Configuration

### helpers.server_settings.ServerSettings.isVehicleRestoreEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Store and Purchases, Vehicles

### helpers.server_settings.ServerSettings.isWTREnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.limitedUIConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.liveOpsWebEventsConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Events and Handlers, XML and Game Configuration

### helpers.server_settings.ServerSettings.lootBoxesTooltipConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.mapbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.pbhConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.peripheryRoutingConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.personalReservesConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.playLimitsConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.preModerationConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.prestigeConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.prestigeMilestonesConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.productCatalog

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Store and Purchases, XML and Game Configuration

### helpers.server_settings.ServerSettings.rankedBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Resources and Configuration

### helpers.server_settings.ServerSettings.recertificationFormState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.referralProgramConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.regionals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.rewardBookId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.roaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.shop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Store and Purchases, XML and Game Configuration

### helpers.server_settings.ServerSettings.spgRedesignFeatures

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.squadPremiumBonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Store and Purchases, XML and Game Configuration

### helpers.server_settings.ServerSettings.steamShadeConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.stronghold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.telecomConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.tournament

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.uiLogging

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.unitAssemblerConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.vehiclePostProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Resources and Configuration, Vehicles

### helpers.server_settings.ServerSettings.w2gtConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.wgcg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.wgnp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.ServerSettings.winbackConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.ServerSettings.xppToConvert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.SwitchState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "DISABLED", 
    "ENABLED", 
    "HIDDEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.TOURNAMENT_CONFIG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tournament_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration, Clans and Team Play, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.WinbackConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings.WinbackConfig"
  ]
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.WinbackConfig.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.WinbackConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.WinbackConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.WinbackConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings.WinbackConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.WinbackConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._AdvancedAchievementsConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._AdvancedAchievementsConfig"
  ]
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Progression and Economy, XML and Game Configuration

### helpers.server_settings._AdvancedAchievementsConfig.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._AdvancedAchievementsConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Progression and Economy, XML and Game Configuration

### helpers.server_settings._AdvancedAchievementsConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._AdvancedAchievementsConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Progression and Economy, XML and Game Configuration

### helpers.server_settings._AdvancedAchievementsConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._AdvancedAchievementsConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Progression and Economy, XML and Game Configuration

### helpers.server_settings._BlueprintsConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "allowConversion", 
    "countAndDiscountByLevels", 
    "defaults", 
    "enabled", 
    "getAllianceConversionCoeffs", 
    "getFragmentCount", 
    "getFragmentDiscount", 
    "getRequiredFragmentsForConversion", 
    "isBlueprintModeChange", 
    "isBlueprintsAvailable", 
    "useBlueprints"
  ], 
  "bases": [
    "helpers.server_settings._BlueprintsConfig"
  ]
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._BlueprintsConfig.allowConversion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._BlueprintsConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._BlueprintsConfig.countAndDiscountByLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._BlueprintsConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._BlueprintsConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._BlueprintsConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._BlueprintsConfig.enabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._BlueprintsConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._BlueprintsConfig.getAllianceConversionCoeffs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._BlueprintsConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._BlueprintsConfig.getFragmentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._BlueprintsConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._BlueprintsConfig.getFragmentDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._BlueprintsConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._BlueprintsConfig.getRequiredFragmentsForConversion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._BlueprintsConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._BlueprintsConfig.isBlueprintModeChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._BlueprintsConfig"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._BlueprintsConfig.isBlueprintsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._BlueprintsConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._BlueprintsConfig.useBlueprints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._BlueprintsConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._ESportCurrentSeason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "defaults", 
    "getFinishTime", 
    "getID", 
    "getStartTime"
  ], 
  "bases": [
    "helpers.server_settings._ESportSeason"
  ]
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings._ESportCurrentSeason.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._ESportCurrentSeason"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings._ESportCurrentSeason.getFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._ESportCurrentSeason"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings._ESportCurrentSeason.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._ESportCurrentSeason"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings._ESportCurrentSeason.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._ESportCurrentSeason"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings._ExchangeRatesConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "asDict", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._ExchangeRatesConfig"
  ]
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._ExchangeRatesConfig.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._ExchangeRatesConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._ExchangeRatesConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._ExchangeRatesConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._FrontlineSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "defaults"
  ], 
  "bases": [
    "helpers.server_settings._FrontlineSettings"
  ]
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings._FrontlineSettings.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._FrontlineSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings._IngameTournamentConfigByTournamentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_preprocessData", 
    "defaults"
  ], 
  "bases": [
    "helpers.server_settings.SettingsBlock"
  ]
}

**Additional Topics:** Resources and Configuration, Clans and Team Play, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._IngameTournamentConfigByTournamentType._preprocessData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._IngameTournamentConfigByTournamentType"
}

**Additional Topics:** Resources and Configuration, Clans and Team Play, Client-Server Communication, Platform and System Integration

### helpers.server_settings._IngameTournamentConfigByTournamentType.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._IngameTournamentConfigByTournamentType"
}

**Additional Topics:** Resources and Configuration, Clans and Team Play, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._LimitedUIConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "hasRules", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._LimitedUIConfig"
  ]
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._LimitedUIConfig.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._LimitedUIConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._LimitedUIConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._LimitedUIConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._LimitedUIConfig.hasRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._LimitedUIConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._LimitedUIConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._LimitedUIConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._RegionalSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "defaults", 
    "getDayStartingTime", 
    "getGameDayStartingTime", 
    "getWeekStartingDay"
  ], 
  "bases": [
    "helpers.server_settings._RegionalSettings"
  ]
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings._RegionalSettings.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._RegionalSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings._RegionalSettings.getDayStartingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._RegionalSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings._RegionalSettings.getGameDayStartingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._RegionalSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings._RegionalSettings.getWeekStartingDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._RegionalSettings"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings._ServerInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "centerID", 
    "dbidMax", 
    "dbidMin", 
    "isPlayerHome", 
    "regionCode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings._ServerInfo.isPlayerHome

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._ServerInfo"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings._SpgRedesignFeatures

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "defaults", 
    "isStunEnabled"
  ], 
  "bases": [
    "helpers.server_settings._SpgRedesignFeatures"
  ]
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings._SpgRedesignFeatures.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._SpgRedesignFeatures"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings._SpgRedesignFeatures.isStunEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._SpgRedesignFeatures"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings._TournamentSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "defaults", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._TournamentSettings"
  ]
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings._TournamentSettings.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._TournamentSettings"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings._TournamentSettings.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._TournamentSettings"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings._W2GTConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "asDict", 
    "getTimeLimitByStage", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._W2GTConfig"
  ]
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._W2GTConfig.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._W2GTConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._W2GTConfig.getTimeLimitByStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._W2GTConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._W2GTConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings._W2GTConfig"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, XML and Game Configuration

### helpers.server_settings._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.chain"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.chain"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.makeTupleByDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ntClass, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.decode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.decode([encoding[,errors]]) -> string or unicode

Decodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeDecodeError. Other possible values are 'ignore' and 'replace'
as well as any other name registered with codecs.register_error that is
able to handle UnicodeDecodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.encode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.encode([encoding[,errors]]) -> string or unicode

Encodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeEncodeError. Other possible values are 'ignore', 'replace' and
'xmlcharrefreplace' as well as any other name registered with
codecs.register_error that can handle UnicodeEncodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.endswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.endswith(suffix[, start[, end]]) -> bool

Return True if S ends with the specified suffix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
suffix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.find

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.find(sub [,start [,end]]) -> int

Return the lowest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.istitle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.istitle() -> bool

Return True if S is a titlecased string and there is at least one
character in S, i.e. upper- and titlecase characters may only
follow uncased characters and lowercase characters only cased ones.
Return False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.rfind

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rfind(sub [,start [,end]]) -> int

Return the highest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.rsplit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rsplit([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string, starting at the end of the string and
working to the front.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified, any whitespace string
is a separator.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.split

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.split([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified or is None, any
whitespace string is a separator and empty strings are
removed from the result.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.startswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.startswith(prefix[, start[, end]]) -> bool

Return True if S starts with the specified prefix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
prefix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.strip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.strip([chars]) -> unicode

Return a copy of the string S with leading and trailing
whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.translate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.translate(table) -> unicode

Return a copy of the string S, where all characters have been mapped
through the given translation table, which must be a mapping of
Unicode ordinals to Unicode ordinals, Unicode strings or None.
Unmapped characters are left untouched. Characters mapped to None
are deleted.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Localization and Text, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### helpers.server_settings.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.server_settings.unicode"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

## Relationships

- helpers.server_settings._BlueprintsConfig - **INHERITS** -> helpers.server_settings._BlueprintsConfig (Runtime class __bases__)
- helpers.server_settings._BlueprintsConfig - **DECLARES_METHOD** -> helpers.server_settings._BlueprintsConfig.useBlueprints (Runtime class dictionary)
- helpers.server_settings._BlueprintsConfig - **DECLARES_METHOD** -> helpers.server_settings._BlueprintsConfig.isBlueprintModeChange (Runtime class dictionary)
- helpers.server_settings._BlueprintsConfig - **DECLARES_METHOD** -> helpers.server_settings._BlueprintsConfig.getRequiredFragmentsForConversion (Runtime class dictionary)
- helpers.server_settings._BlueprintsConfig - **DECLARES_METHOD** -> helpers.server_settings._BlueprintsConfig.getFragmentDiscount (Runtime class dictionary)
- helpers.server_settings._BlueprintsConfig - **DECLARES_METHOD** -> helpers.server_settings._BlueprintsConfig.allowConversion (Runtime class dictionary)
- helpers.server_settings._BlueprintsConfig - **DECLARES_METHOD** -> helpers.server_settings._BlueprintsConfig.enabled (Runtime class dictionary)
- helpers.server_settings._BlueprintsConfig - **DECLARES_METHOD** -> helpers.server_settings._BlueprintsConfig.getFragmentCount (Runtime class dictionary)
- helpers.server_settings._BlueprintsConfig - **DECLARES_METHOD** -> helpers.server_settings._BlueprintsConfig.getAllianceConversionCoeffs (Runtime class dictionary)
- helpers.server_settings._BlueprintsConfig - **DECLARES_METHOD** -> helpers.server_settings._BlueprintsConfig.defaults (Runtime class dictionary)
- helpers.server_settings._BlueprintsConfig - **DECLARES_METHOD** -> helpers.server_settings._BlueprintsConfig.countAndDiscountByLevels (Runtime class dictionary)
- helpers.server_settings._BlueprintsConfig - **DECLARES_METHOD** -> helpers.server_settings._BlueprintsConfig.isBlueprintsAvailable (Runtime class dictionary)
- helpers.server_settings._IngameTournamentConfigByTournamentType - **INHERITS** -> helpers.server_settings.SettingsBlock (Runtime class __bases__)
- helpers.server_settings._IngameTournamentConfigByTournamentType - **DECLARES_METHOD** -> helpers.server_settings._IngameTournamentConfigByTournamentType._preprocessData (Runtime class dictionary)
- helpers.server_settings._IngameTournamentConfigByTournamentType - **DECLARES_METHOD** -> helpers.server_settings._IngameTournamentConfigByTournamentType.defaults (Runtime class dictionary)
- helpers.server_settings.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings.chain - **DECLARES_METHOD** -> helpers.server_settings.chain.from_iterable (Runtime class dictionary)
- helpers.server_settings.chain - **DECLARES_METHOD** -> helpers.server_settings.chain.next (Runtime class dictionary)
- helpers.server_settings.WinbackConfig - **INHERITS** -> helpers.server_settings.WinbackConfig (Runtime class __bases__)
- helpers.server_settings.WinbackConfig - **DECLARES_METHOD** -> helpers.server_settings.WinbackConfig.asDict (Runtime class dictionary)
- helpers.server_settings.WinbackConfig - **DECLARES_METHOD** -> helpers.server_settings.WinbackConfig.defaults (Runtime class dictionary)
- helpers.server_settings.WinbackConfig - **DECLARES_METHOD** -> helpers.server_settings.WinbackConfig.replace (Runtime class dictionary)
- helpers.server_settings - **IMPORTS** -> functools (Runtime module namespace reference)
- helpers.server_settings.ServerSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.shop (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isPlayerSubscriptionsEntrypointHidden (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getConfigModel (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.epicBattles (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isReferralProgramEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateReactiveCommunicationConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isLootBoxEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.bwHallOfFame (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.lootBoxesTooltipConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getBattlePassConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.battleMattersConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getDisabledPersonalMissions (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isAnonymizerEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.personalReservesConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateCollectionsConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isOffersEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getPetSystemConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.regionals (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isVehicleComparingEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isPremiumInPostBattleEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isHofEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateEventBattles (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateVehiclePostProgressionConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.liveOpsWebEventsConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isBattleBoostersEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.clanProfile (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateLiveOpsWebEventsConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isAutoSellCheckBoxEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateAdvancedAchievementsConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isMapsTrainingEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getSeniorityAwardsConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.prestigeMilestonesConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.epicMetaGame (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateExchangeRates (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isSkillComponentsEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.blueprintsConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isTournamentEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.giftSystemConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.winbackConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.preModerationConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateTournamentsConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateBlueprintsConvertSaleConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isPlayerSubscriptionsEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.abFeatureTestConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getAdditionalBonusConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateWgcg (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isLeaguesEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateEULA (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.eula (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updatePlayLimitsConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateMapbox (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.peripheryRoutingConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateABFeatureTestConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.steamShadeConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isDogTagInBattleEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateLimitedUIConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isFieldPostEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.challengesConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isCommandBattleEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateW2GTConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.frontline (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isPMBattleProgressEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.battleRoyale (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isDogTagCustomizationScreenEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isSandboxEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isStorageEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.exchangeRates (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isEpicBattleEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__getGlobalSetting (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateBattleMatters (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateShop (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isGlobalMapEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updatePreModerationConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.recertificationFormState (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getCustomizationQuestsConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getMarathonConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.update (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.xppToConvert (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.pbhConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateLootBoxesTooltipConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.vehiclePostProgression (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.roaming (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getAchievements20GeneralConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getCrystalRewardConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.playLimitsConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isLinkWithHoFEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isPersonalMissionsEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.limitedUIConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getPreferredMapsConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isElenEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.spgRedesignFeatures (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getDisabledPMOperations (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isTankmanRestoreEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getRandomMapsForDemonstrator (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updatePersonalReserves (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.referralProgramConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateEpic (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.ingameTournamentConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isTelecomRentalsEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isVehicleRestoreEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isWTREnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateBlueprints (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.uiLogging (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.set (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateProgressiveReward (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getPremiumXPBonus (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isEpicRandomAchievementsEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isSessionStatsEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.w2gtConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getTradeInConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getDogTagsConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getPremQuestsConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isLegacyModeSelectorEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.advancedAchievementsConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isPromoLoggingEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getSquadRestrictions (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getOptionalDevicesUsageConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isShopDataChangedInDiff (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getDailyQuestConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.mapbox (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.telecomConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isHangarGeneralChatEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateUILogging (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isDogTagInPostBattleEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getLootBoxesTooltipConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.wgcg (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getPremiumCreditsBonus (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.productCatalog (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isMentoringLicenseEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getClansConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isManualEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isDogTagComponentUnlockingEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isStrongholdsEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getPiggyBankConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isJunkCrewConversionEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.elenUpdateInterval (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isTrainingBattleEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getMiscGUISettings (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getLootBoxSystemConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isDogTagEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updatePeripheryRoutingConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.rewardBookId (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateSteamShadeConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.tournament (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.wgnp (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateReferralProgramConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isCustomizationEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateIngameTournamentConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isCrewBooksSaleEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.eventBattlesConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getLootBoxConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateGiftSystemConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isBlueprintDataChangedInDiff (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isBattleNotifierEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updatePreBattleHighlightsConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getEasyTankEquip (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getReactiveCommunicationConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getActiveTestConfirmationConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getProgressiveRewardConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateRanked (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateWinbackConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getRandomBattleLevelsForDemonstrator (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.rankedBattles (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isTrophyDevicesEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isEpicRandomEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.prestigeConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateUnitAssemblerConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updatePrestigeMilestonesConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateSquadBonus (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getBlueprintsConvertSaleConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateLootBoxSystemConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isCrewBooksPurchaseEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getMagneticAutoAimConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isCollectorVehicleEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.eSportCurrentSeason (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateClanProfile (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateEasyTankEquipConfig (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateWgnp (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getSettings (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.squadPremiumBonus (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.getHeroVehicles (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isChatEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isDogTagsBattleMarkerEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isPhysicsSoundEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.stronghold (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.fileServer (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isNationChangeEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isEpicRandomMarkOfMasteryEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isLootBoxesEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateSeniorityAwards (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.clear (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings._ServerSettings__updateBattleRoyale (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isPreferredMapsEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.unitAssemblerConfig (Runtime property descriptor)
- helpers.server_settings.ServerSettings - **DECLARES_METHOD** -> helpers.server_settings.ServerSettings.isEpicRandomMarksOnGunEnabled (Runtime class dictionary)
- helpers.server_settings.ServerSettings - **DECLARES_PROPERTY** -> helpers.server_settings.ServerSettings.collectionsConfig (Runtime property descriptor)
- helpers.server_settings._ServerInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings._ServerInfo - **DECLARES_METHOD** -> helpers.server_settings._ServerInfo.isPlayerHome (Runtime class dictionary)
- helpers.server_settings.LuiRuleTypes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- helpers.server_settings.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.upper (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.isnumeric (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.startswith (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.lstrip (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.rpartition (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.replace (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.isdigit (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.endswith (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.splitlines (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.expandtabs (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.strip (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.ljust (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.isdecimal (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.rjust (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.isalnum (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.rindex (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.capitalize (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.format (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.find (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.decode (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.isalpha (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.split (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.rstrip (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode._formatter_parser (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.translate (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.istitle (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.index (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.swapcase (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.islower (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.zfill (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.rsplit (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.encode (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.count (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.lower (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.join (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.center (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.partition (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.rfind (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.isspace (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode._formatter_field_name_split (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.title (Runtime class dictionary)
- helpers.server_settings.unicode - **DECLARES_METHOD** -> helpers.server_settings.unicode.isupper (Runtime class dictionary)
- helpers.server_settings.RankedBattlesConfig - **INHERITS** -> helpers.server_settings.RankedBattlesConfig (Runtime class __bases__)
- helpers.server_settings.RankedBattlesConfig - **DECLARES_METHOD** -> helpers.server_settings.RankedBattlesConfig.asDict (Runtime class dictionary)
- helpers.server_settings.RankedBattlesConfig - **DECLARES_METHOD** -> helpers.server_settings.RankedBattlesConfig.defaults (Runtime class dictionary)
- helpers.server_settings.RankedBattlesConfig - **DECLARES_METHOD** -> helpers.server_settings.RankedBattlesConfig.replace (Runtime class dictionary)
- helpers.server_settings.SeniorityAwardsConfig - **INHERITS** -> helpers.server_settings.SeniorityAwardsConfig (Runtime class __bases__)
- helpers.server_settings.SeniorityAwardsConfig - **DECLARES_METHOD** -> helpers.server_settings.SeniorityAwardsConfig.asDict (Runtime class dictionary)
- helpers.server_settings.SeniorityAwardsConfig - **DECLARES_METHOD** -> helpers.server_settings.SeniorityAwardsConfig.replace (Runtime class dictionary)
- helpers.server_settings.SYSTEM_MESSAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings.SYSTEM_MESSAGES - **DECLARES_METHOD** -> helpers.server_settings.SYSTEM_MESSAGES.all (Runtime class dictionary)
- helpers.server_settings.SYSTEM_MESSAGES - **DECLARES_METHOD** -> helpers.server_settings.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- helpers.server_settings.SYSTEM_MESSAGES - **DECLARES_METHOD** -> helpers.server_settings.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- helpers.server_settings.SYSTEM_MESSAGES - **DECLARES_METHOD** -> helpers.server_settings.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- helpers.server_settings.SYSTEM_MESSAGES - **DECLARES_METHOD** -> helpers.server_settings.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- helpers.server_settings.SYSTEM_MESSAGES - **DECLARES_METHOD** -> helpers.server_settings.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- helpers.server_settings.SYSTEM_MESSAGES - **DECLARES_METHOD** -> helpers.server_settings.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- helpers.server_settings.SYSTEM_MESSAGES - **DECLARES_METHOD** -> helpers.server_settings.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- helpers.server_settings.SYSTEM_MESSAGES - **DECLARES_METHOD** -> helpers.server_settings.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- helpers.server_settings._RegionalSettings - **INHERITS** -> helpers.server_settings._RegionalSettings (Runtime class __bases__)
- helpers.server_settings._RegionalSettings - **DECLARES_METHOD** -> helpers.server_settings._RegionalSettings.getWeekStartingDay (Runtime class dictionary)
- helpers.server_settings._RegionalSettings - **DECLARES_METHOD** -> helpers.server_settings._RegionalSettings.getGameDayStartingTime (Runtime class dictionary)
- helpers.server_settings._RegionalSettings - **DECLARES_METHOD** -> helpers.server_settings._RegionalSettings.defaults (Runtime class dictionary)
- helpers.server_settings._RegionalSettings - **DECLARES_METHOD** -> helpers.server_settings._RegionalSettings.getDayStartingTime (Runtime class dictionary)
- helpers.server_settings.IngameTournamentType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- helpers.server_settings.IngameTournamentType - **DECLARES_METHOD** -> helpers.server_settings.IngameTournamentType._member_type_ (Runtime class dictionary)
- helpers.server_settings._LimitedUIConfig - **INHERITS** -> helpers.server_settings._LimitedUIConfig (Runtime class __bases__)
- helpers.server_settings._LimitedUIConfig - **DECLARES_METHOD** -> helpers.server_settings._LimitedUIConfig.hasRules (Runtime class dictionary)
- helpers.server_settings._LimitedUIConfig - **DECLARES_METHOD** -> helpers.server_settings._LimitedUIConfig.asDict (Runtime class dictionary)
- helpers.server_settings._LimitedUIConfig - **DECLARES_METHOD** -> helpers.server_settings._LimitedUIConfig.defaults (Runtime class dictionary)
- helpers.server_settings._LimitedUIConfig - **DECLARES_METHOD** -> helpers.server_settings._LimitedUIConfig.replace (Runtime class dictionary)
- helpers.server_settings._ESportCurrentSeason - **INHERITS** -> helpers.server_settings._ESportSeason (Runtime class __bases__)
- helpers.server_settings._ESportCurrentSeason - **DECLARES_METHOD** -> helpers.server_settings._ESportCurrentSeason.defaults (Runtime class dictionary)
- helpers.server_settings._ESportCurrentSeason - **DECLARES_METHOD** -> helpers.server_settings._ESportCurrentSeason.getFinishTime (Runtime class dictionary)
- helpers.server_settings._ESportCurrentSeason - **DECLARES_METHOD** -> helpers.server_settings._ESportCurrentSeason.getID (Runtime class dictionary)
- helpers.server_settings._ESportCurrentSeason - **DECLARES_METHOD** -> helpers.server_settings._ESportCurrentSeason.getStartTime (Runtime class dictionary)
- helpers.server_settings._TournamentSettings - **INHERITS** -> helpers.server_settings._TournamentSettings (Runtime class __bases__)
- helpers.server_settings._TournamentSettings - **DECLARES_METHOD** -> helpers.server_settings._TournamentSettings.defaults (Runtime class dictionary)
- helpers.server_settings._TournamentSettings - **DECLARES_METHOD** -> helpers.server_settings._TournamentSettings.replace (Runtime class dictionary)
- helpers.server_settings._FrontlineSettings - **INHERITS** -> helpers.server_settings._FrontlineSettings (Runtime class __bases__)
- helpers.server_settings._FrontlineSettings - **DECLARES_METHOD** -> helpers.server_settings._FrontlineSettings.defaults (Runtime class dictionary)
- helpers.server_settings._W2GTConfig - **INHERITS** -> helpers.server_settings._W2GTConfig (Runtime class __bases__)
- helpers.server_settings._W2GTConfig - **DECLARES_METHOD** -> helpers.server_settings._W2GTConfig.asDict (Runtime class dictionary)
- helpers.server_settings._W2GTConfig - **DECLARES_METHOD** -> helpers.server_settings._W2GTConfig.getTimeLimitByStage (Runtime class dictionary)
- helpers.server_settings._W2GTConfig - **DECLARES_METHOD** -> helpers.server_settings._W2GTConfig.replace (Runtime class dictionary)
- helpers.server_settings._SpgRedesignFeatures - **INHERITS** -> helpers.server_settings._SpgRedesignFeatures (Runtime class __bases__)
- helpers.server_settings._SpgRedesignFeatures - **DECLARES_METHOD** -> helpers.server_settings._SpgRedesignFeatures.isStunEnabled (Runtime class dictionary)
- helpers.server_settings._SpgRedesignFeatures - **DECLARES_METHOD** -> helpers.server_settings._SpgRedesignFeatures.defaults (Runtime class dictionary)
- helpers.server_settings.LiveOpsWebEventsConfig - **INHERITS** -> helpers.server_settings.LiveOpsWebEventsConfig (Runtime class __bases__)
- helpers.server_settings.LiveOpsWebEventsConfig - **DECLARES_METHOD** -> helpers.server_settings.LiveOpsWebEventsConfig.asDict (Runtime class dictionary)
- helpers.server_settings.LiveOpsWebEventsConfig - **DECLARES_METHOD** -> helpers.server_settings.LiveOpsWebEventsConfig.defaults (Runtime class dictionary)
- helpers.server_settings.LiveOpsWebEventsConfig - **DECLARES_METHOD** -> helpers.server_settings.LiveOpsWebEventsConfig.replace (Runtime class dictionary)
- helpers.server_settings - **IMPORTS** -> constants (Runtime module namespace reference)
- helpers.server_settings - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- helpers.server_settings.ChallengesConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings.ChallengesConfig - **DECLARES_PROPERTY** -> helpers.server_settings.ChallengesConfig.specialChallengesIDs (Runtime property descriptor)
- helpers.server_settings.ChallengesConfig - **DECLARES_PROPERTY** -> helpers.server_settings.ChallengesConfig.enabledChallengesIDs (Runtime property descriptor)
- helpers.server_settings.ChallengesConfig - **DECLARES_PROPERTY** -> helpers.server_settings.ChallengesConfig.isEnabled (Runtime property descriptor)
- helpers.server_settings.ChallengesConfig - **DECLARES_PROPERTY** -> helpers.server_settings.ChallengesConfig.challengesIDs (Runtime property descriptor)
- helpers.server_settings.ChallengesConfig - **DECLARES_METHOD** -> helpers.server_settings.ChallengesConfig.getChallengeConfig (Runtime class dictionary)
- helpers.server_settings.ChallengesConfig - **DECLARES_PROPERTY** -> helpers.server_settings.ChallengesConfig.challengesConfigs (Runtime property descriptor)
- helpers.server_settings._AdvancedAchievementsConfig - **INHERITS** -> helpers.server_settings._AdvancedAchievementsConfig (Runtime class __bases__)
- helpers.server_settings._AdvancedAchievementsConfig - **DECLARES_METHOD** -> helpers.server_settings._AdvancedAchievementsConfig.asDict (Runtime class dictionary)
- helpers.server_settings._AdvancedAchievementsConfig - **DECLARES_METHOD** -> helpers.server_settings._AdvancedAchievementsConfig.defaults (Runtime class dictionary)
- helpers.server_settings._AdvancedAchievementsConfig - **DECLARES_METHOD** -> helpers.server_settings._AdvancedAchievementsConfig.replace (Runtime class dictionary)
- helpers.server_settings.GiftEventState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings.PetBonusConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings.PetBonusConfig - **DECLARES_METHOD** -> helpers.server_settings.PetBonusConfig.getBonuses (Runtime class dictionary)
- helpers.server_settings.PetBonusConfig - **DECLARES_METHOD** -> helpers.server_settings.PetBonusConfig.getBonusById (Runtime class dictionary)
- helpers.server_settings.PetBonusConfig - **DECLARES_METHOD** -> helpers.server_settings.PetBonusConfig.getBonusResources (Runtime class dictionary)
- helpers.server_settings._ExchangeRatesConfig - **INHERITS** -> helpers.server_settings._ExchangeRatesConfig (Runtime class __bases__)
- helpers.server_settings._ExchangeRatesConfig - **DECLARES_METHOD** -> helpers.server_settings._ExchangeRatesConfig.asDict (Runtime class dictionary)
- helpers.server_settings._ExchangeRatesConfig - **DECLARES_METHOD** -> helpers.server_settings._ExchangeRatesConfig.replace (Runtime class dictionary)
- helpers.server_settings - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- helpers.server_settings.BONUS_CAPS - **DECLARES_METHOD** -> helpers.server_settings.BONUS_CAPS.init (Runtime class dictionary)
- helpers.server_settings.BONUS_CAPS - **DECLARES_METHOD** -> helpers.server_settings.BONUS_CAPS.checkAny (Runtime class dictionary)
- helpers.server_settings.BONUS_CAPS - **DECLARES_METHOD** -> helpers.server_settings.BONUS_CAPS.get (Runtime class dictionary)
- helpers.server_settings.BONUS_CAPS - **DECLARES_METHOD** -> helpers.server_settings.BONUS_CAPS.check (Runtime class dictionary)
- helpers.server_settings.BONUS_CAPS - **DECLARES_METHOD** -> helpers.server_settings.BONUS_CAPS.checkAll (Runtime class dictionary)
- helpers.server_settings - **IMPORTS** -> typing (Runtime module namespace reference)
- helpers.server_settings.SwitchState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings._crystalRewardInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- helpers.server_settings._crystalRewardInfo - **DECLARES_PROPERTY** -> helpers.server_settings._crystalRewardInfo.loseTop3 (Runtime property descriptor)
- helpers.server_settings._crystalRewardInfo - **DECLARES_PROPERTY** -> helpers.server_settings._crystalRewardInfo.firstTopLength (Runtime property descriptor)
- helpers.server_settings._crystalRewardInfo - **DECLARES_METHOD** -> helpers.server_settings._crystalRewardInfo._make (Runtime class dictionary)
- helpers.server_settings._crystalRewardInfo - **DECLARES_METHOD** -> helpers.server_settings._crystalRewardInfo._replace (Runtime class dictionary)
- helpers.server_settings._crystalRewardInfo - **DECLARES_METHOD** -> helpers.server_settings._crystalRewardInfo._asdict (Runtime class dictionary)
- helpers.server_settings._crystalRewardInfo - **DECLARES_PROPERTY** -> helpers.server_settings._crystalRewardInfo.winTop3 (Runtime property descriptor)
- helpers.server_settings._crystalRewardInfo - **DECLARES_PROPERTY** -> helpers.server_settings._crystalRewardInfo.vehTypeCompDescr (Runtime property descriptor)
- helpers.server_settings._crystalRewardInfo - **DECLARES_PROPERTY** -> helpers.server_settings._crystalRewardInfo.loseTop10 (Runtime property descriptor)
- helpers.server_settings._crystalRewardInfo - **DECLARES_PROPERTY** -> helpers.server_settings._crystalRewardInfo.level (Runtime property descriptor)
- helpers.server_settings._crystalRewardInfo - **DECLARES_PROPERTY** -> helpers.server_settings._crystalRewardInfo.winTop10 (Runtime property descriptor)
- helpers.server_settings._crystalRewardInfo - **DECLARES_PROPERTY** -> helpers.server_settings._crystalRewardInfo.topLength (Runtime property descriptor)
- helpers.server_settings._crystalRewardInfo - **DECLARES_PROPERTY** -> helpers.server_settings._crystalRewardInfo.arenaType (Runtime property descriptor)
- helpers.server_settings._BlueprintsConvertSaleConfig - **INHERITS** -> helpers.server_settings._BlueprintsConvertSaleConfig (Runtime class __bases__)
- helpers.server_settings._BlueprintsConvertSaleConfig - **DECLARES_METHOD** -> helpers.server_settings._BlueprintsConvertSaleConfig.asDict (Runtime class dictionary)
- helpers.server_settings._BlueprintsConvertSaleConfig - **DECLARES_METHOD** -> helpers.server_settings._BlueprintsConvertSaleConfig.isEnabled (Runtime class dictionary)
- helpers.server_settings._BlueprintsConvertSaleConfig - **DECLARES_METHOD** -> helpers.server_settings._BlueprintsConvertSaleConfig.getOptions (Runtime class dictionary)
- helpers.server_settings._BlueprintsConvertSaleConfig - **DECLARES_METHOD** -> helpers.server_settings._BlueprintsConvertSaleConfig.replace (Runtime class dictionary)
- helpers.server_settings - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- helpers.server_settings - **IMPORTS** -> post_progression_common (Runtime module namespace reference)
- helpers.server_settings.ReferralProgramConfig - **INHERITS** -> helpers.server_settings.ReferralProgramConfig (Runtime class __bases__)
- helpers.server_settings.ReferralProgramConfig - **DECLARES_METHOD** -> helpers.server_settings.ReferralProgramConfig.asDict (Runtime class dictionary)
- helpers.server_settings.ReferralProgramConfig - **DECLARES_METHOD** -> helpers.server_settings.ReferralProgramConfig.defaults (Runtime class dictionary)
- helpers.server_settings.ReferralProgramConfig - **DECLARES_METHOD** -> helpers.server_settings.ReferralProgramConfig.replace (Runtime class dictionary)
- helpers.server_settings - **IMPORTS** -> copy (Runtime module namespace reference)
- helpers.server_settings.PetSystemServerSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings.PetSystemServerSettings - **DECLARES_METHOD** -> helpers.server_settings.PetSystemServerSettings.getPetSynergyConfig (Runtime class dictionary)
- helpers.server_settings.PetSystemServerSettings - **DECLARES_METHOD** -> helpers.server_settings.PetSystemServerSettings.getPetPromoConfig (Runtime class dictionary)
- helpers.server_settings.PetSystemServerSettings - **DECLARES_METHOD** -> helpers.server_settings.PetSystemServerSettings.getPetGeneralConfig (Runtime class dictionary)
- helpers.server_settings.PetSystemServerSettings - **DECLARES_METHOD** -> helpers.server_settings.PetSystemServerSettings.getPetEventConfig (Runtime class dictionary)
- helpers.server_settings.PetSystemServerSettings - **DECLARES_METHOD** -> helpers.server_settings.PetSystemServerSettings.getPetBonusConfig (Runtime class dictionary)
- helpers.server_settings.PetSystemServerSettings - **DECLARES_METHOD** -> helpers.server_settings.PetSystemServerSettings.getPetsConfig (Runtime class dictionary)
- helpers.server_settings._Wgcg - **INHERITS** -> helpers.server_settings._Wgcg (Runtime class __bases__)
- helpers.server_settings._Wgcg - **DECLARES_METHOD** -> helpers.server_settings._Wgcg.isJwtEnabled (Runtime class dictionary)
- helpers.server_settings._Wgcg - **DECLARES_METHOD** -> helpers.server_settings._Wgcg.isEnabled (Runtime class dictionary)
- helpers.server_settings._Wgcg - **DECLARES_METHOD** -> helpers.server_settings._Wgcg.getLoginOnStart (Runtime class dictionary)
- helpers.server_settings._Wgcg - **DECLARES_METHOD** -> helpers.server_settings._Wgcg.getGateUrl (Runtime class dictionary)
- helpers.server_settings._Wgcg - **DECLARES_METHOD** -> helpers.server_settings._Wgcg.defaults (Runtime class dictionary)
- helpers.server_settings._Wgcg - **DECLARES_METHOD** -> helpers.server_settings._Wgcg.getAccessorType (Runtime class dictionary)
- helpers.server_settings._UILogging - **INHERITS** -> helpers.server_settings._UILogging (Runtime class __bases__)
- helpers.server_settings._UILogging - **DECLARES_METHOD** -> helpers.server_settings._UILogging.defaults (Runtime class dictionary)
- helpers.server_settings._UILogging - **DECLARES_METHOD** -> helpers.server_settings._UILogging.isEnabled (Runtime class dictionary)
- helpers.server_settings._IngameTournamentShopConfig - **INHERITS** -> helpers.server_settings.SettingsBlock (Runtime class __bases__)
- helpers.server_settings._IngameTournamentShopConfig - **DECLARES_METHOD** -> helpers.server_settings._IngameTournamentShopConfig._preprocessData (Runtime class dictionary)
- helpers.server_settings._IngameTournamentShopConfig - **DECLARES_METHOD** -> helpers.server_settings._IngameTournamentShopConfig.defaults (Runtime class dictionary)
- helpers.server_settings.PeripheryRoutingConfig - **INHERITS** -> helpers.server_settings._PeripheryRoutingConfig (Runtime class __bases__)
- helpers.server_settings.PeripheryRoutingConfig - **DECLARES_METHOD** -> helpers.server_settings.PeripheryRoutingConfig.defaults (Runtime class dictionary)
- helpers.server_settings.PeripheryRoutingConfig - **DECLARES_METHOD** -> helpers.server_settings.PeripheryRoutingConfig.replace (Runtime class dictionary)
- helpers.server_settings._SquadPremiumBonus - **INHERITS** -> helpers.server_settings._SquadPremiumBonus (Runtime class __bases__)
- helpers.server_settings._SquadPremiumBonus - **DECLARES_METHOD** -> helpers.server_settings._SquadPremiumBonus.defaults (Runtime class dictionary)
- helpers.server_settings._SquadPremiumBonus - **DECLARES_METHOD** -> helpers.server_settings._SquadPremiumBonus._SquadPremiumBonus__extractFields (Runtime class dictionary)
- helpers.server_settings._SquadPremiumBonus - **DECLARES_METHOD** -> helpers.server_settings._SquadPremiumBonus.create (Runtime class dictionary)
- helpers.server_settings._SquadPremiumBonus - **DECLARES_METHOD** -> helpers.server_settings._SquadPremiumBonus.replace (Runtime class dictionary)
- helpers.server_settings.PremiumConfigs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings._EpicMetaGameConfig - **INHERITS** -> helpers.server_settings._EpicMetaGameConfig (Runtime class __bases__)
- helpers.server_settings._EpicMetaGameConfig - **DECLARES_METHOD** -> helpers.server_settings._EpicMetaGameConfig.asDict (Runtime class dictionary)
- helpers.server_settings._EpicMetaGameConfig - **DECLARES_METHOD** -> helpers.server_settings._EpicMetaGameConfig.replace (Runtime class dictionary)
- helpers.server_settings.PetConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings.PetConfig - **DECLARES_METHOD** -> helpers.server_settings.PetConfig.getPets (Runtime class dictionary)
- helpers.server_settings.PetConfig - **DECLARES_METHOD** -> helpers.server_settings.PetConfig.getPetUnlockedBonuses (Runtime class dictionary)
- helpers.server_settings.PetConfig - **DECLARES_METHOD** -> helpers.server_settings.PetConfig.getAvailableBonuses (Runtime class dictionary)
- helpers.server_settings.PetConfig - **DECLARES_METHOD** -> helpers.server_settings.PetConfig.getPetUnlockedNamesIDs (Runtime class dictionary)
- helpers.server_settings.PetConfig - **DECLARES_METHOD** -> helpers.server_settings.PetConfig.getPetType (Runtime class dictionary)
- helpers.server_settings.PetConfig - **DECLARES_METHOD** -> helpers.server_settings.PetConfig.getStockNames (Runtime class dictionary)
- helpers.server_settings.PetConfig - **DECLARES_METHOD** -> helpers.server_settings.PetConfig.getPetNotInShop (Runtime class dictionary)
- helpers.server_settings.PetConfig - **DECLARES_METHOD** -> helpers.server_settings.PetConfig.getPetBreed (Runtime class dictionary)
- helpers.server_settings.PetConfig - **DECLARES_METHOD** -> helpers.server_settings.PetConfig.getPet (Runtime class dictionary)
- helpers.server_settings.PetConfig - **DECLARES_METHOD** -> helpers.server_settings.PetConfig.getPetUniqueEvents (Runtime class dictionary)
- helpers.server_settings.PetConfig - **DECLARES_METHOD** -> helpers.server_settings.PetConfig.getPetPrice (Runtime class dictionary)
- helpers.server_settings.PetConfig - **DECLARES_METHOD** -> helpers.server_settings.PetConfig.getPetNames (Runtime class dictionary)
- helpers.server_settings.PetConfig - **DECLARES_METHOD** -> helpers.server_settings.PetConfig.getPetSynergyGroupID (Runtime class dictionary)
- helpers.server_settings.PetConfig - **DECLARES_METHOD** -> helpers.server_settings.PetConfig.getIsDefaultNameLocked (Runtime class dictionary)
- helpers.server_settings.PetConfig - **DECLARES_METHOD** -> helpers.server_settings.PetConfig.getDefaultNameId (Runtime class dictionary)
- helpers.server_settings.PetConfig - **DECLARES_METHOD** -> helpers.server_settings.PetConfig.getAvailableNames (Runtime class dictionary)
- helpers.server_settings - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- helpers.server_settings._MapboxConfig - **INHERITS** -> helpers.server_settings._MapboxConfig (Runtime class __bases__)
- helpers.server_settings._MapboxConfig - **DECLARES_METHOD** -> helpers.server_settings._MapboxConfig.asDict (Runtime class dictionary)
- helpers.server_settings._MapboxConfig - **DECLARES_METHOD** -> helpers.server_settings._MapboxConfig.defaults (Runtime class dictionary)
- helpers.server_settings._MapboxConfig - **DECLARES_METHOD** -> helpers.server_settings._MapboxConfig.replace (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings.Achievements20GeneralConfig - **DECLARES_METHOD** -> helpers.server_settings.Achievements20GeneralConfig.getStagesOfWTR (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig - **DECLARES_METHOD** -> helpers.server_settings.Achievements20GeneralConfig._getAutoGeneratingRules (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig - **DECLARES_METHOD** -> helpers.server_settings.Achievements20GeneralConfig._getLayout (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig - **DECLARES_METHOD** -> helpers.server_settings.Achievements20GeneralConfig.getAutoGeneratingMainRules (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig - **DECLARES_METHOD** -> helpers.server_settings.Achievements20GeneralConfig.isSummaryEnabled (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig - **DECLARES_METHOD** -> helpers.server_settings.Achievements20GeneralConfig.isWTREnabled (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig - **DECLARES_METHOD** -> helpers.server_settings.Achievements20GeneralConfig.getRequiredCountOfBattles (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig - **DECLARES_METHOD** -> helpers.server_settings.Achievements20GeneralConfig.getAutoGeneratingExtraRules (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig - **DECLARES_METHOD** -> helpers.server_settings.Achievements20GeneralConfig.getManualRules (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig - **DECLARES_METHOD** -> helpers.server_settings.Achievements20GeneralConfig.isLayoutEnabled (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig - **DECLARES_METHOD** -> helpers.server_settings.Achievements20GeneralConfig.isLogSettingLayoutEnabled (Runtime class dictionary)
- helpers.server_settings.Achievements20GeneralConfig - **DECLARES_METHOD** -> helpers.server_settings.Achievements20GeneralConfig.getLayoutLength (Runtime class dictionary)
- helpers.server_settings._IngameTournamentConfig - **INHERITS** -> helpers.server_settings.SettingsBlock (Runtime class __bases__)
- helpers.server_settings._IngameTournamentConfig - **DECLARES_METHOD** -> helpers.server_settings._IngameTournamentConfig._preprocessData (Runtime class dictionary)
- helpers.server_settings._IngameTournamentConfig - **DECLARES_METHOD** -> helpers.server_settings._IngameTournamentConfig.defaults (Runtime class dictionary)
- helpers.server_settings._BwProductCatalog - **INHERITS** -> helpers.server_settings._BwProductCatalog (Runtime class __bases__)
- helpers.server_settings._BwProductCatalog - **DECLARES_METHOD** -> helpers.server_settings._BwProductCatalog.defaults (Runtime class dictionary)
- helpers.server_settings._Wgnp - **INHERITS** -> helpers.server_settings._Wgnp (Runtime class __bases__)
- helpers.server_settings._Wgnp - **DECLARES_METHOD** -> helpers.server_settings._Wgnp.getUrl (Runtime class dictionary)
- helpers.server_settings._Wgnp - **DECLARES_METHOD** -> helpers.server_settings._Wgnp.defaults (Runtime class dictionary)
- helpers.server_settings._Wgnp - **DECLARES_METHOD** -> helpers.server_settings._Wgnp.isEnabled (Runtime class dictionary)
- helpers.server_settings._Wgnp - **DECLARES_METHOD** -> helpers.server_settings._Wgnp.isRenameApiEnabled (Runtime class dictionary)
- helpers.server_settings.GiftEventConfig - **INHERITS** -> helpers.server_settings._GiftEventConfig (Runtime class __bases__)
- helpers.server_settings.GiftEventConfig - **DECLARES_PROPERTY** -> helpers.server_settings.GiftEventConfig.isEnabled (Runtime property descriptor)
- helpers.server_settings.GiftEventConfig - **DECLARES_METHOD** -> helpers.server_settings.GiftEventConfig.defaults (Runtime class dictionary)
- helpers.server_settings.GiftEventConfig - **DECLARES_PROPERTY** -> helpers.server_settings.GiftEventConfig.isDisabled (Runtime property descriptor)
- helpers.server_settings.GiftEventConfig - **DECLARES_PROPERTY** -> helpers.server_settings.GiftEventConfig.isSuspended (Runtime property descriptor)
- helpers.server_settings.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- helpers.server_settings.Event - **DECLARES_METHOD** -> helpers.server_settings.Event.clear (Runtime class dictionary)
- helpers.server_settings._EULA - **INHERITS** -> helpers.server_settings._EULA (Runtime class __bases__)
- helpers.server_settings._EULA - **DECLARES_METHOD** -> helpers.server_settings._EULA.isDemoAccEnabled (Runtime class dictionary)
- helpers.server_settings._EULA - **DECLARES_METHOD** -> helpers.server_settings._EULA.defaults (Runtime class dictionary)
- helpers.server_settings._EULA - **DECLARES_METHOD** -> helpers.server_settings._EULA.isSteamAccEnabled (Runtime class dictionary)
- helpers.server_settings._EULA - **DECLARES_METHOD** -> helpers.server_settings._EULA.isEnabled (Runtime class dictionary)
- helpers.server_settings.CollectorVehicleConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings - **IMPORTS** -> pet_system_common.pet_constants (Runtime module namespace reference)
- helpers.server_settings.PersonalReservesConfig - **INHERITS** -> helpers.server_settings._PersonalReserves (Runtime class __bases__)
- helpers.server_settings.PersonalReservesConfig - **DECLARES_METHOD** -> helpers.server_settings.PersonalReservesConfig.defaults (Runtime class dictionary)
- helpers.server_settings.PersonalReservesConfig - **DECLARES_METHOD** -> helpers.server_settings.PersonalReservesConfig.replace (Runtime class dictionary)
- helpers.server_settings.PetSynergyConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings.PetSynergyConfig - **DECLARES_METHOD** -> helpers.server_settings.PetSynergyConfig.getSynergyById (Runtime class dictionary)
- helpers.server_settings.PetSynergyConfig - **DECLARES_METHOD** -> helpers.server_settings.PetSynergyConfig.getSynergeyDecayDays (Runtime class dictionary)
- helpers.server_settings.PetSynergyConfig - **DECLARES_METHOD** -> helpers.server_settings.PetSynergyConfig.getSynergyLevels (Runtime class dictionary)
- helpers.server_settings.PetSynergyConfig - **DECLARES_METHOD** -> helpers.server_settings.PetSynergyConfig.getSynergyDecayPoints (Runtime class dictionary)
- helpers.server_settings.PetSynergyConfig - **DECLARES_METHOD** -> helpers.server_settings.PetSynergyConfig.getSynergyPoints (Runtime class dictionary)
- helpers.server_settings.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings.ReprInjector - **DECLARES_METHOD** -> helpers.server_settings.ReprInjector.simple (Runtime class dictionary)
- helpers.server_settings.ReprInjector - **DECLARES_METHOD** -> helpers.server_settings.ReprInjector.withParent (Runtime class dictionary)
- helpers.server_settings._IngameTournamentShowmatchConfig - **INHERITS** -> helpers.server_settings.SettingsBlock (Runtime class __bases__)
- helpers.server_settings._IngameTournamentShowmatchConfig - **DECLARES_METHOD** -> helpers.server_settings._IngameTournamentShowmatchConfig.defaults (Runtime class dictionary)
- helpers.server_settings.ModifiersContext - **INHERITS** -> future.types.newobject.newobject (Runtime class __bases__)
- helpers.server_settings.ModifiersContext - **DECLARES_PROPERTY** -> helpers.server_settings.ModifiersContext.modificationCtx (Runtime property descriptor)
- helpers.server_settings.ModifiersContext - **DECLARES_PROPERTY** -> helpers.server_settings.ModifiersContext.modifiers (Runtime property descriptor)
- helpers.server_settings.CollectionsConfig - **INHERITS** -> collections_common.CollectionsConfig (Runtime class __bases__)
- helpers.server_settings.CollectionsConfig - **DECLARES_METHOD** -> helpers.server_settings.CollectionsConfig.replace (Runtime class dictionary)
- helpers.server_settings.CollectionsConfig - **DECLARES_METHOD** -> helpers.server_settings.CollectionsConfig.getRawData (Runtime class dictionary)
- helpers.server_settings.CollectionsConfig - **DECLARES_METHOD** -> helpers.server_settings.CollectionsConfig.getCollection (Runtime class dictionary)
- helpers.server_settings.CollectionsConfig - **DECLARES_METHOD** -> helpers.server_settings.CollectionsConfig._CollectionsConfig__packCollectionConfigs (Runtime class dictionary)
- helpers.server_settings._EventBattlesConfig - **INHERITS** -> helpers.server_settings._EventBattlesConfig (Runtime class __bases__)
- helpers.server_settings._EventBattlesConfig - **DECLARES_METHOD** -> helpers.server_settings._EventBattlesConfig.asDict (Runtime class dictionary)
- helpers.server_settings._EventBattlesConfig - **DECLARES_METHOD** -> helpers.server_settings._EventBattlesConfig.defaults (Runtime class dictionary)
- helpers.server_settings._EventBattlesConfig - **DECLARES_METHOD** -> helpers.server_settings._EventBattlesConfig.replace (Runtime class dictionary)
- helpers.server_settings._SteamShadeConfig - **INHERITS** -> helpers.server_settings._SteamShadeConfig (Runtime class __bases__)
- helpers.server_settings._SteamShadeConfig - **DECLARES_METHOD** -> helpers.server_settings._SteamShadeConfig.asDict (Runtime class dictionary)
- helpers.server_settings._SteamShadeConfig - **DECLARES_METHOD** -> helpers.server_settings._SteamShadeConfig.defaults (Runtime class dictionary)
- helpers.server_settings._SteamShadeConfig - **DECLARES_METHOD** -> helpers.server_settings._SteamShadeConfig.replace (Runtime class dictionary)
- helpers.server_settings.BonusCapsConst - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings.RoamingSettings - **INHERITS** -> helpers.server_settings.RoamingSettings (Runtime class __bases__)
- helpers.server_settings.RoamingSettings - **DECLARES_METHOD** -> helpers.server_settings.RoamingSettings.getCurrentCenterID (Runtime class dictionary)
- helpers.server_settings.RoamingSettings - **DECLARES_METHOD** -> helpers.server_settings.RoamingSettings.isEnabled (Runtime class dictionary)
- helpers.server_settings.RoamingSettings - **DECLARES_METHOD** -> helpers.server_settings.RoamingSettings.getPlayerHome (Runtime class dictionary)
- helpers.server_settings.RoamingSettings - **DECLARES_METHOD** -> helpers.server_settings.RoamingSettings.isPlayerInRoaming (Runtime class dictionary)
- helpers.server_settings.RoamingSettings - **DECLARES_METHOD** -> helpers.server_settings.RoamingSettings.getHomeCenterID (Runtime class dictionary)
- helpers.server_settings.RoamingSettings - **DECLARES_METHOD** -> helpers.server_settings.RoamingSettings.isSameRealm (Runtime class dictionary)
- helpers.server_settings.RoamingSettings - **DECLARES_METHOD** -> helpers.server_settings.RoamingSettings.defaults (Runtime class dictionary)
- helpers.server_settings.RoamingSettings - **DECLARES_METHOD** -> helpers.server_settings.RoamingSettings.isInRoaming (Runtime class dictionary)
- helpers.server_settings.RoamingSettings - **DECLARES_METHOD** -> helpers.server_settings.RoamingSettings.getRoamingServers (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getChapterBorders (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getMaxChapterLevel (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.isSeasonTimeOver (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_PROPERTY** -> helpers.server_settings.BattlePassConfig.postProgressionChapterID (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig - **DECLARES_PROPERTY** -> helpers.server_settings.BattlePassConfig.vehLevelCaps (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getRewardByMask (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_PROPERTY** -> helpers.server_settings.BattlePassConfig.chapters (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig - **DECLARES_PROPERTY** -> helpers.server_settings.BattlePassConfig.finalOfferTime (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.capBonus (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.vehicleContribution (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getBattlePassCost (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.isGameModeEnabled (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.capBonusList (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getChapterIDs (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.isExtraChapter (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getFreeReward (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getRegularChapterIds (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.isDisabled (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getTankmenScreens (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.iterRewardRanges (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_PROPERTY** -> helpers.server_settings.BattlePassConfig.seasonNum (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getMainChapterIds (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_PROPERTY** -> helpers.server_settings.BattlePassConfig.seasonFinish (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getChapterExpireTimestamp (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getSpecialVehicles (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getChapterStarterPack (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getChapter (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.bonusPointsList (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_PROPERTY** -> helpers.server_settings.BattlePassConfig.seasonID (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getChapterLevels (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getChapterRewards (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getAllRegularChaptersStarterPack (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_PROPERTY** -> helpers.server_settings.BattlePassConfig.seasonStart (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getAvailableStyles (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.isSpecialVehicle (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_PROPERTY** -> helpers.server_settings.BattlePassConfig.isHoliday (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getSpecialVehiclesByGameMode (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getRewardByType (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_PROPERTY** -> helpers.server_settings.BattlePassConfig.postProgressionCycleLength (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.vehicleCapacity (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_PROPERTY** -> helpers.server_settings.BattlePassConfig.currentCollectionId (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.isBuyingAllowed (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_PROPERTY** -> helpers.server_settings.BattlePassConfig.isPostProgressionPresent (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.isActive (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getTags (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.isRegularChapter (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.capBonusForVehTypeCompDescr (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_PROPERTY** -> helpers.server_settings.BattlePassConfig.vehCDCaps (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getSeasonRewards (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getExtraChapterIds (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getPaidReward (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_PROPERTY** -> helpers.server_settings.BattlePassConfig.points (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig - **DECLARES_PROPERTY** -> helpers.server_settings.BattlePassConfig.mode (Runtime property descriptor)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.isPaused (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getMaxChapterPoints (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getChapterStyleID (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.isEnabled (Runtime class dictionary)
- helpers.server_settings.BattlePassConfig - **DECLARES_METHOD** -> helpers.server_settings.BattlePassConfig.getRewardTypes (Runtime class dictionary)
- helpers.server_settings.PM_SWITCHES - **INHERITS** -> potapov_quests.PQ_SWITCHES (Runtime class __bases__)
- helpers.server_settings.LootBoxesTooltipConfig - **INHERITS** -> helpers.server_settings.LootBoxesTooltipConfig (Runtime class __bases__)
- helpers.server_settings.LootBoxesTooltipConfig - **DECLARES_METHOD** -> helpers.server_settings.LootBoxesTooltipConfig.asDict (Runtime class dictionary)
- helpers.server_settings.LootBoxesTooltipConfig - **DECLARES_METHOD** -> helpers.server_settings.LootBoxesTooltipConfig.replace (Runtime class dictionary)
- helpers.server_settings._ReactiveCommunicationConfig - **INHERITS** -> helpers.server_settings._ReactiveCommunicationConfig (Runtime class __bases__)
- helpers.server_settings._ReactiveCommunicationConfig - **DECLARES_METHOD** -> helpers.server_settings._ReactiveCommunicationConfig.asDict (Runtime class dictionary)
- helpers.server_settings._ProgressiveReward - **INHERITS** -> helpers.server_settings._ProgressiveReward (Runtime class __bases__)
- helpers.server_settings._ProgressiveReward - **DECLARES_METHOD** -> helpers.server_settings._ProgressiveReward.replace (Runtime class dictionary)
- helpers.server_settings.BattleRoyaleConfig - **INHERITS** -> helpers.server_settings.BattleRoyaleConfig (Runtime class __bases__)
- helpers.server_settings.BattleRoyaleConfig - **DECLARES_METHOD** -> helpers.server_settings.BattleRoyaleConfig.defaults (Runtime class dictionary)
- helpers.server_settings.BattleRoyaleConfig - **DECLARES_METHOD** -> helpers.server_settings.BattleRoyaleConfig.asDict (Runtime class dictionary)
- helpers.server_settings.BattleRoyaleConfig - **DECLARES_METHOD** -> helpers.server_settings.BattleRoyaleConfig.replace (Runtime class dictionary)
- helpers.server_settings.BattleRoyaleConfig - **DECLARES_METHOD** -> helpers.server_settings.BattleRoyaleConfig._BattleRoyaleConfig__packStpCoinAwardConfig (Runtime class dictionary)
- helpers.server_settings.GiftEventID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings.PetGeneralConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings.PetGeneralConfig - **DECLARES_PROPERTY** -> helpers.server_settings.PetGeneralConfig.eventsMaxBattles (Runtime property descriptor)
- helpers.server_settings.PetGeneralConfig - **DECLARES_PROPERTY** -> helpers.server_settings.PetGeneralConfig.eventsMinBattles (Runtime property descriptor)
- helpers.server_settings.PetGeneralConfig - **DECLARES_PROPERTY** -> helpers.server_settings.PetGeneralConfig.showCaseEnabled (Runtime property descriptor)
- helpers.server_settings.PetGeneralConfig - **DECLARES_PROPERTY** -> helpers.server_settings.PetGeneralConfig.eventsPerDay (Runtime property descriptor)
- helpers.server_settings.PetGeneralConfig - **DECLARES_PROPERTY** -> helpers.server_settings.PetGeneralConfig.bonusesPerDay (Runtime property descriptor)
- helpers.server_settings.PetGeneralConfig - **DECLARES_PROPERTY** -> helpers.server_settings.PetGeneralConfig.isEnabled (Runtime property descriptor)
- helpers.server_settings.PrestigeMilestonesConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings.PrestigeMilestonesConfig - **DECLARES_PROPERTY** -> helpers.server_settings.PrestigeMilestonesConfig.milestones (Runtime property descriptor)
- helpers.server_settings.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- helpers.server_settings.Configs - **DECLARES_METHOD** -> helpers.server_settings.Configs._member_type_ (Runtime class dictionary)
- helpers.server_settings.PlayLimitsConfig - **INHERITS** -> helpers.server_settings.PlayLimitsConfig (Runtime class __bases__)
- helpers.server_settings.PlayLimitsConfig - **DECLARES_METHOD** -> helpers.server_settings.PlayLimitsConfig.asDict (Runtime class dictionary)
- helpers.server_settings.PlayLimitsConfig - **DECLARES_METHOD** -> helpers.server_settings.PlayLimitsConfig.defaults (Runtime class dictionary)
- helpers.server_settings.PlayLimitsConfig - **DECLARES_METHOD** -> helpers.server_settings.PlayLimitsConfig.replace (Runtime class dictionary)
- helpers.server_settings.PetEventConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings.PetEventConfig - **DECLARES_METHOD** -> helpers.server_settings.PetEventConfig.getEventById (Runtime class dictionary)
- helpers.server_settings.PetEventConfig - **DECLARES_METHOD** -> helpers.server_settings.PetEventConfig.getEventType (Runtime class dictionary)
- helpers.server_settings.PetEventConfig - **DECLARES_METHOD** -> helpers.server_settings.PetEventConfig.getEventRewardID (Runtime class dictionary)
- helpers.server_settings.PetEventConfig - **DECLARES_METHOD** -> helpers.server_settings.PetEventConfig.getEvents (Runtime class dictionary)
- helpers.server_settings._ABFeatureTestConfig - **INHERITS** -> helpers.server_settings._ABFeatureTestConfig (Runtime class __bases__)
- helpers.server_settings._ABFeatureTestConfig - **DECLARES_METHOD** -> helpers.server_settings._ABFeatureTestConfig.asDict (Runtime class dictionary)
- helpers.server_settings._ABFeatureTestConfig - **DECLARES_METHOD** -> helpers.server_settings._ABFeatureTestConfig.defaults (Runtime class dictionary)
- helpers.server_settings._ABFeatureTestConfig - **DECLARES_METHOD** -> helpers.server_settings._ABFeatureTestConfig.replace (Runtime class dictionary)
- helpers.server_settings._BwShop - **INHERITS** -> helpers.server_settings._BwShop (Runtime class __bases__)
- helpers.server_settings._BwShop - **DECLARES_METHOD** -> helpers.server_settings._BwShop.replace (Runtime class dictionary)
- helpers.server_settings.BattleParams - **INHERITS** -> future.types.newobject.newobject (Runtime class __bases__)
- helpers.server_settings._ClanProfile - **INHERITS** -> helpers.server_settings._ClanProfile (Runtime class __bases__)
- helpers.server_settings._ClanProfile - **DECLARES_METHOD** -> helpers.server_settings._ClanProfile.defaults (Runtime class dictionary)
- helpers.server_settings._ClanProfile - **DECLARES_METHOD** -> helpers.server_settings._ClanProfile.isEnabled (Runtime class dictionary)
- helpers.server_settings.GiftSystemConfig - **INHERITS** -> helpers.server_settings._GiftSystemConfig (Runtime class __bases__)
- helpers.server_settings.GiftSystemConfig - **DECLARES_METHOD** -> helpers.server_settings.GiftSystemConfig._GiftSystemConfig__getItemToEventMap (Runtime class dictionary)
- helpers.server_settings.GiftSystemConfig - **DECLARES_METHOD** -> helpers.server_settings.GiftSystemConfig.defaults (Runtime class dictionary)
- helpers.server_settings.GiftSystemConfig - **DECLARES_METHOD** -> helpers.server_settings.GiftSystemConfig._GiftSystemConfig__packEventConfigs (Runtime class dictionary)
- helpers.server_settings.GiftSystemConfig - **DECLARES_METHOD** -> helpers.server_settings.GiftSystemConfig.replace (Runtime class dictionary)
- helpers.server_settings._BwHallOfFame - **INHERITS** -> helpers.server_settings._BwHallOfFame (Runtime class __bases__)
- helpers.server_settings._BwHallOfFame - **DECLARES_METHOD** -> helpers.server_settings._BwHallOfFame.defaults (Runtime class dictionary)
- helpers.server_settings.VehiclePostProgressionConfig - **INHERITS** -> helpers.server_settings._VehiclePostProgression (Runtime class __bases__)
- helpers.server_settings.VehiclePostProgressionConfig - **DECLARES_PROPERTY** -> helpers.server_settings.VehiclePostProgressionConfig.isRoleSlotEnabled (Runtime property descriptor)
- helpers.server_settings.VehiclePostProgressionConfig - **DECLARES_PROPERTY** -> helpers.server_settings.VehiclePostProgressionConfig.isEnabled (Runtime property descriptor)
- helpers.server_settings.VehiclePostProgressionConfig - **DECLARES_METHOD** -> helpers.server_settings.VehiclePostProgressionConfig.replace (Runtime class dictionary)
- helpers.server_settings.VehiclePostProgressionConfig - **DECLARES_METHOD** -> helpers.server_settings.VehiclePostProgressionConfig.defaults (Runtime class dictionary)
- helpers.server_settings.VehiclePostProgressionConfig - **DECLARES_METHOD** -> helpers.server_settings.VehiclePostProgressionConfig.isSetupSwitchEnabled (Runtime class dictionary)
- helpers.server_settings.LootBoxSystemEventConfig - **INHERITS** -> helpers.server_settings._LootBoxSystemEventConfig (Runtime class __bases__)
- helpers.server_settings.LootBoxSystemEventConfig - **DECLARES_METHOD** -> helpers.server_settings.LootBoxSystemEventConfig.getActiveTime (Runtime class dictionary)
- helpers.server_settings.ClientReqStrategy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings._crystalRewardConfigSection - **INHERITS** -> helpers.server_settings._crystalRewardConfigSection (Runtime class __bases__)
- helpers.server_settings._PreBattleHighlightsConfig - **INHERITS** -> helpers.server_settings.PreBattleHighlightsConfig (Runtime class __bases__)
- helpers.server_settings._PreBattleHighlightsConfig - **DECLARES_METHOD** -> helpers.server_settings._PreBattleHighlightsConfig.defaults (Runtime class dictionary)
- helpers.server_settings._PreBattleHighlightsConfig - **DECLARES_METHOD** -> helpers.server_settings._PreBattleHighlightsConfig.replace (Runtime class dictionary)
- helpers.server_settings._StrongholdSettings - **INHERITS** -> helpers.server_settings._StrongholdSettings (Runtime class __bases__)
- helpers.server_settings._StrongholdSettings - **DECLARES_METHOD** -> helpers.server_settings._StrongholdSettings.defaults (Runtime class dictionary)
- helpers.server_settings.EasyTankEquipConfig - **INHERITS** -> helpers.server_settings.EasyTankEquipConfig (Runtime class __bases__)
- helpers.server_settings.EasyTankEquipConfig - **DECLARES_METHOD** -> helpers.server_settings.EasyTankEquipConfig.asDict (Runtime class dictionary)
- helpers.server_settings.EasyTankEquipConfig - **DECLARES_METHOD** -> helpers.server_settings.EasyTankEquipConfig.replace (Runtime class dictionary)
- helpers.server_settings._TelecomConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings._TelecomConfig - **DECLARES_METHOD** -> helpers.server_settings._TelecomConfig.getInternetProvider (Runtime class dictionary)
- helpers.server_settings._TelecomConfig - **DECLARES_METHOD** -> helpers.server_settings._TelecomConfig.defaults (Runtime class dictionary)
- helpers.server_settings.PrestigeConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings.PrestigeConfig - **DECLARES_PROPERTY** -> helpers.server_settings.PrestigeConfig.prestigeCoefficient (Runtime property descriptor)
- helpers.server_settings.PrestigeConfig - **DECLARES_METHOD** -> helpers.server_settings.PrestigeConfig.getSortedMainGrades (Runtime class dictionary)
- helpers.server_settings.PrestigeConfig - **DECLARES_PROPERTY** -> helpers.server_settings.PrestigeConfig.prestigePoints (Runtime property descriptor)
- helpers.server_settings.PrestigeConfig - **DECLARES_PROPERTY** -> helpers.server_settings.PrestigeConfig.isEnabled (Runtime property descriptor)
- helpers.server_settings.PrestigeConfig - **DECLARES_PROPERTY** -> helpers.server_settings.PrestigeConfig.defaultMaxLevel (Runtime property descriptor)
- helpers.server_settings.PrestigeConfig - **DECLARES_METHOD** -> helpers.server_settings.PrestigeConfig.getSortedGrades (Runtime class dictionary)
- helpers.server_settings.PrestigeConfig - **DECLARES_PROPERTY** -> helpers.server_settings.PrestigeConfig.grades (Runtime property descriptor)
- helpers.server_settings.PrestigeConfig - **DECLARES_METHOD** -> helpers.server_settings.PrestigeConfig.GradeKeys (Runtime class dictionary)
- helpers.server_settings.PrestigeConfig - **DECLARES_METHOD** -> helpers.server_settings.PrestigeConfig.getVehiclePoints (Runtime class dictionary)
- helpers.server_settings.PreModerationConfig - **INHERITS** -> helpers.server_settings._PreModerationConfig (Runtime class __bases__)
- helpers.server_settings.PreModerationConfig - **DECLARES_METHOD** -> helpers.server_settings.PreModerationConfig.defaults (Runtime class dictionary)
- helpers.server_settings.PreModerationConfig - **DECLARES_METHOD** -> helpers.server_settings.PreModerationConfig.replace (Runtime class dictionary)
- helpers.server_settings.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- helpers.server_settings.PetPromoConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings.PetPromoConfig - **DECLARES_METHOD** -> helpers.server_settings.PetPromoConfig.getSources (Runtime class dictionary)
- helpers.server_settings.PetPromoConfig - **DECLARES_METHOD** -> helpers.server_settings.PetPromoConfig.getPets (Runtime class dictionary)
- helpers.server_settings.PetPromoConfig - **DECLARES_METHOD** -> helpers.server_settings.PetPromoConfig.getUrl (Runtime class dictionary)
- helpers.server_settings.PetPromoConfig - **DECLARES_METHOD** -> helpers.server_settings.PetPromoConfig.isEnabled (Runtime class dictionary)
- helpers.server_settings.PetPromoConfig - **DECLARES_METHOD** -> helpers.server_settings.PetPromoConfig.getAvailablePets (Runtime class dictionary)
- helpers.server_settings.PetPromoConfig - **DECLARES_METHOD** -> helpers.server_settings.PetPromoConfig.getShopUrl (Runtime class dictionary)
- helpers.server_settings._BattleMattersConfig - **INHERITS** -> helpers.server_settings._BattleMattersConfig (Runtime class __bases__)
- helpers.server_settings._BattleMattersConfig - **DECLARES_METHOD** -> helpers.server_settings._BattleMattersConfig.asDict (Runtime class dictionary)
- helpers.server_settings._BattleMattersConfig - **DECLARES_METHOD** -> helpers.server_settings._BattleMattersConfig.defaults (Runtime class dictionary)
- helpers.server_settings._BattleMattersConfig - **DECLARES_METHOD** -> helpers.server_settings._BattleMattersConfig.replace (Runtime class dictionary)
- helpers.server_settings - **IMPORTS** -> logging (Runtime module namespace reference)
- helpers.server_settings - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- helpers.server_settings.ClansConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings._UnitAssemblerConfig - **INHERITS** -> helpers.server_settings._UnitAssemblerConfig (Runtime class __bases__)
- helpers.server_settings._UnitAssemblerConfig - **DECLARES_METHOD** -> helpers.server_settings._UnitAssemblerConfig.isTankLevelPreferenceEnabled (Runtime class dictionary)
- helpers.server_settings._UnitAssemblerConfig - **DECLARES_METHOD** -> helpers.server_settings._UnitAssemblerConfig.isPrebattleSupported (Runtime class dictionary)
- helpers.server_settings._UnitAssemblerConfig - **DECLARES_METHOD** -> helpers.server_settings._UnitAssemblerConfig.asDict (Runtime class dictionary)
- helpers.server_settings._UnitAssemblerConfig - **DECLARES_METHOD** -> helpers.server_settings._UnitAssemblerConfig.getConfigOfQueue (Runtime class dictionary)
- helpers.server_settings._UnitAssemblerConfig - **DECLARES_METHOD** -> helpers.server_settings._UnitAssemblerConfig.getAllowedTankLevels (Runtime class dictionary)
- helpers.server_settings._UnitAssemblerConfig - **DECLARES_METHOD** -> helpers.server_settings._UnitAssemblerConfig.isVoicePreferenceEnabled (Runtime class dictionary)
- helpers.server_settings._UnitAssemblerConfig - **DECLARES_METHOD** -> helpers.server_settings._UnitAssemblerConfig.replace (Runtime class dictionary)
- helpers.server_settings._UnitAssemblerConfig - **DECLARES_METHOD** -> helpers.server_settings._UnitAssemblerConfig.defaults (Runtime class dictionary)
- helpers.server_settings._UnitAssemblerConfig - **DECLARES_METHOD** -> helpers.server_settings._UnitAssemblerConfig.isAssemblingEnabled (Runtime class dictionary)
- helpers.server_settings._UnitAssemblerConfig - **DECLARES_METHOD** -> helpers.server_settings._UnitAssemblerConfig.getExtendTierFilter (Runtime class dictionary)
- helpers.server_settings.EpicGameConfig - **INHERITS** -> helpers.server_settings.EpicGameConfig (Runtime class __bases__)
- helpers.server_settings.EpicGameConfig - **DECLARES_METHOD** -> helpers.server_settings.EpicGameConfig.asDict (Runtime class dictionary)
- helpers.server_settings.EpicGameConfig - **DECLARES_METHOD** -> helpers.server_settings.EpicGameConfig.defaults (Runtime class dictionary)
- helpers.server_settings.EpicGameConfig - **DECLARES_METHOD** -> helpers.server_settings.EpicGameConfig.replace (Runtime class dictionary)
- helpers.server_settings._FileServerSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.server_settings._FileServerSettings - **DECLARES_METHOD** -> helpers.server_settings._FileServerSettings.getRareAchievement128x128Url (Runtime class dictionary)
- helpers.server_settings._FileServerSettings - **DECLARES_METHOD** -> helpers.server_settings._FileServerSettings.getClanEmblemBySize (Runtime class dictionary)
- helpers.server_settings._FileServerSettings - **DECLARES_METHOD** -> helpers.server_settings._FileServerSettings.getCollectionsContentConfigUrl (Runtime class dictionary)
- helpers.server_settings._FileServerSettings - **DECLARES_METHOD** -> helpers.server_settings._FileServerSettings.getOffersRootUrl (Runtime class dictionary)
- helpers.server_settings._FileServerSettings - **DECLARES_METHOD** -> helpers.server_settings._FileServerSettings.getMissionsDecorationUrl (Runtime class dictionary)
- helpers.server_settings._FileServerSettings - **DECLARES_METHOD** -> helpers.server_settings._FileServerSettings.getClanEmblem64x64VehicleUrl (Runtime class dictionary)
- helpers.server_settings._FileServerSettings - **DECLARES_METHOD** -> helpers.server_settings._FileServerSettings.getUrls (Runtime class dictionary)
- helpers.server_settings._FileServerSettings - **DECLARES_METHOD** -> helpers.server_settings._FileServerSettings.getMissionsTokenImageUrl (Runtime class dictionary)
- helpers.server_settings._FileServerSettings - **DECLARES_METHOD** -> helpers.server_settings._FileServerSettings.getGameLoadingConfigUrl (Runtime class dictionary)
- helpers.server_settings._FileServerSettings - **DECLARES_METHOD** -> helpers.server_settings._FileServerSettings.getRareAchievement67x71Url (Runtime class dictionary)
- helpers.server_settings._FileServerSettings - **DECLARES_METHOD** -> helpers.server_settings._FileServerSettings.getRareAchievementTextsUrl (Runtime class dictionary)
- helpers.server_settings._FileServerSettings - **DECLARES_METHOD** -> helpers.server_settings._FileServerSettings.getMissionsTokenDescrsUrl (Runtime class dictionary)
- helpers.server_settings._FileServerSettings - **DECLARES_METHOD** -> helpers.server_settings._FileServerSettings.defaults (Runtime class dictionary)
- helpers.server_settings._FileServerSettings - **DECLARES_METHOD** -> helpers.server_settings._FileServerSettings._FileServerSettings__getUrl (Runtime class dictionary)
- helpers.server_settings._FileServerSettings - **DECLARES_METHOD** -> helpers.server_settings._FileServerSettings.getServiceRecordCustomizationRootUrl (Runtime class dictionary)
- helpers.server_settings._crystalRewardsConfig - **INHERITS** -> helpers.server_settings._crystalRewardsConfig (Runtime class __bases__)
- helpers.server_settings._crystalRewardsConfig - **DECLARES_METHOD** -> helpers.server_settings._crystalRewardsConfig._crystalRewardsConfig__isCrystalEarnPossible (Runtime class dictionary)
- helpers.server_settings._crystalRewardsConfig - **DECLARES_METHOD** -> helpers.server_settings._crystalRewardsConfig.isCrystalEarnPossible (Runtime class dictionary)
- helpers.server_settings._crystalRewardsConfig - **DECLARES_METHOD** -> helpers.server_settings._crystalRewardsConfig.getLevelsRewardInfoData (Runtime class dictionary)
- helpers.server_settings._crystalRewardsConfig - **DECLARES_METHOD** -> helpers.server_settings._crystalRewardsConfig.getVehiclesRewardInfoData (Runtime class dictionary)
- helpers.server_settings._crystalRewardsConfig - **DECLARES_METHOD** -> helpers.server_settings._crystalRewardsConfig._crystalRewardsConfig__makeRewardInfo (Runtime class dictionary)
- helpers.server_settings.BattleModifiers - **INHERITS** -> battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- helpers.server_settings.BattleModifiers - **INHERITS** -> battle_modifiers_common.battle_modifiers.BattleModifiers (Runtime class __bases__)
- helpers.server_settings.BattleModifiers - **DECLARES_METHOD** -> helpers.server_settings.BattleModifiers.get (Runtime class dictionary)
- helpers.server_settings.BattleModifiers - **DECLARES_METHOD** -> helpers.server_settings.BattleModifiers.domain (Runtime class dictionary)
- helpers.server_settings.BattleModifiers - **DECLARES_METHOD** -> helpers.server_settings.BattleModifiers._initFromConfig (Runtime class dictionary)
- helpers.server_settings.BattleModifiers - **DECLARES_METHOD** -> helpers.server_settings.BattleModifiers.getConstantsModification (Runtime class dictionary)
- helpers.server_settings.BattleModifiers - **DECLARES_METHOD** -> helpers.server_settings.BattleModifiers.getVehicleModification (Runtime class dictionary)
- helpers.server_settings.BattleModifiers - **DECLARES_METHOD** -> helpers.server_settings.BattleModifiers.getVsePlansByAspect (Runtime class dictionary)
- helpers.server_settings.BattleModifiers - **DECLARES_METHOD** -> helpers.server_settings.BattleModifiers.retrieveDescr (Runtime class dictionary)
- helpers.server_settings.BattleModifiers - **DECLARES_METHOD** -> helpers.server_settings.BattleModifiers.id (Runtime class dictionary)
- helpers.server_settings.BattleModifiers - **DECLARES_METHOD** -> helpers.server_settings.BattleModifiers.haveScope (Runtime class dictionary)
- helpers.server_settings.BattleModifiers - **DECLARES_METHOD** -> helpers.server_settings.BattleModifiers._BattleModifiers__makeId (Runtime class dictionary)
- helpers.server_settings.BattleModifiers - **DECLARES_METHOD** -> helpers.server_settings.BattleModifiers.descr (Runtime class dictionary)
- helpers.server_settings.BattleModifiers - **DECLARES_METHOD** -> helpers.server_settings.BattleModifiers._initFromDescr (Runtime class dictionary)
- helpers.server_settings.BattleModifiers - **DECLARES_METHOD** -> helpers.server_settings.BattleModifiers.clearVehicleModifications (Runtime class dictionary)
- helpers.server_settings.BattleModifiers - **DECLARES_METHOD** -> helpers.server_settings.BattleModifiers.haveDomain (Runtime class dictionary)
- helpers.server_settings.BattleModifiers - **DECLARES_METHOD** -> helpers.server_settings.BattleModifiers.getConstantsOriginal (Runtime class dictionary)
- helpers.server_settings.BattleModifiers - **DECLARES_METHOD** -> helpers.server_settings.BattleModifiers.scope (Runtime class dictionary)
- helpers.server_settings.BattleModifiers - **DECLARES_METHOD** -> helpers.server_settings.BattleModifiers.clearConstantsModifications (Runtime class dictionary)
- helpers.server_settings._LootBoxSystemConfig - **INHERITS** -> helpers.server_settings._LootBoxSystemConfig (Runtime class __bases__)
- helpers.server_settings._LootBoxSystemConfig - **DECLARES_METHOD** -> helpers.server_settings._LootBoxSystemConfig._LootBoxSystemConfig__packEventConfigs (Runtime class dictionary)
- helpers.server_settings._LootBoxSystemConfig - **DECLARES_METHOD** -> helpers.server_settings._LootBoxSystemConfig.replace (Runtime class dictionary)