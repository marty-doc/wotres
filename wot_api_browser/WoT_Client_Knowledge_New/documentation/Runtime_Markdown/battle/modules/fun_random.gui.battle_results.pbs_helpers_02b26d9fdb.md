# fun_random.gui.battle_results.pbs_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/fun_random.gui.battle_results.pbs_helpers
- **Objects:** 48
- **Updated:** 2026-12-02 10:59:21

## Objects

### fun_random.gui.battle_results.pbs_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/battle_results/pbs_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "BRPS", 
    "CurrenciesConstants", 
    "FunRewardTypes", 
    "IFunRandomController", 
    "UNKNOWN_EVENT_ID", 
    "_ADD_XP_BONUS_AVAILABLE_STATUSES", 
    "_ADD_XP_BONUS_AVAILABLE_STATUSES_FOR_PREM", 
    "_CAPS", 
    "_CURRENCY_TO_PREM_BONUS_CAPS_MAP", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "first", 
    "getAdvertising", 
    "getDirectMoneyRecords", 
    "getEventID", 
    "getTmenXp", 
    "getTotalGoldToShow", 
    "getTotalTMenXPToShow", 
    "isCreditsShown", 
    "isCrystalShown", 
    "isFreeXpShown", 
    "isFunAddXpBonusStatusAcceptable", 
    "isGoldShown", 
    "isPremiumAdvertisingShown", 
    "isTmenXpShown", 
    "isXpShown", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.BRPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "PLUS_EARNINGS", 
    "PLUS_INFO", 
    "PLUS_YOU_ROCK", 
    "PREMIUM_ADVERTISING", 
    "PREMIUM_BONUS", 
    "PREMIUM_EARNINGS", 
    "PREMIUM_INFO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.CurrenciesConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "COMMON_CURRENCY", 
    "CREDITS", 
    "CRYSTAL", 
    "FREE_XP", 
    "GOLD", 
    "MULTY_FREE_XP", 
    "MULTY_XP", 
    "TMEN_XP", 
    "XP_COST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.FunRewardTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CREDITS", 
    "CRYSTALS", 
    "FREE_XP", 
    "GOLD", 
    "TANKMEN_XP", 
    "XP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.pbs_helpers.FunRewardTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.pbs_helpers.FunRewardTypes"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.pbs_helpers.IFunRandomController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "IFunHiddenVehicles", 
    "IFunNotifications", 
    "IFunProgressions", 
    "IFunSubModesHolder", 
    "IFunSubModesInfo", 
    "IFunSubSystem", 
    "IFunSubscription", 
    "getConfigurationModel", 
    "getSettings", 
    "hiddenVehicles", 
    "isEnabled", 
    "isFunRandomPrbActive", 
    "isOnlyFunRandomVehicle", 
    "notifications", 
    "progressions", 
    "selectFunRandomBattle", 
    "setDesiredSubModeID", 
    "subModesHolder", 
    "subModesInfo", 
    "subscription"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.IFunRandomController.IFunHiddenVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.pbs_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.battle_results.pbs_helpers.IFunRandomController.IFunNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.pbs_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.battle_results.pbs_helpers.IFunRandomController.IFunProgressions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.pbs_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.pbs_helpers.IFunRandomController.IFunSubModesHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.pbs_helpers.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.IFunRandomController.IFunSubModesInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.pbs_helpers.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.IFunRandomController.IFunSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.pbs_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### fun_random.gui.battle_results.pbs_helpers.IFunRandomController.IFunSubscription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.pbs_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.IFunRandomController.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.pbs_helpers.IFunRandomController"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### fun_random.gui.battle_results.pbs_helpers.IFunRandomController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.pbs_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.battle_results.pbs_helpers.IFunRandomController.hiddenVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.pbs_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.battle_results.pbs_helpers.IFunRandomController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.pbs_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.IFunRandomController.isFunRandomPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.pbs_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.IFunRandomController.isOnlyFunRandomVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.pbs_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### fun_random.gui.battle_results.pbs_helpers.IFunRandomController.notifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.pbs_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### fun_random.gui.battle_results.pbs_helpers.IFunRandomController.progressions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.pbs_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.pbs_helpers.IFunRandomController.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.pbs_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.IFunRandomController.setDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.pbs_helpers.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.IFunRandomController.subModesHolder

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.pbs_helpers.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.IFunRandomController.subModesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.pbs_helpers.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.IFunRandomController.subscription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.pbs_helpers.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.UNKNOWN_EVENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.battle_results.pbs_helpers._CAPS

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

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers._CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.pbs_helpers._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers._CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.pbs_helpers._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers._CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.pbs_helpers._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers._CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.pbs_helpers._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers._CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.pbs_helpers._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.getAdvertising

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extractor, record, label, battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.getDirectMoneyRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.getEventID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.battle_results.pbs_helpers.getTmenXp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.getTotalGoldToShow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.getTotalTMenXPToShow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.isCreditsShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, hasFines, _, reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.pbs_helpers.isCrystalShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, hasFines, _, __)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.isFreeXpShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, hasFines, rewardValues, reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.isFunAddXpBonusStatusAcceptable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (status, reusable, hasPremiumPlus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.isGoldShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, hasFines, rewardValues, reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.isPremiumAdvertisingShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### fun_random.gui.battle_results.pbs_helpers.isTmenXpShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.pbs_helpers.isXpShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, hasFines, _, reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- fun_random.gui.battle_results.pbs_helpers.BRPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.pbs_helpers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.battle_results.pbs_helpers._CAPS - **DECLARES_METHOD** -> fun_random.gui.battle_results.pbs_helpers._CAPS.init (Runtime class dictionary)
- fun_random.gui.battle_results.pbs_helpers._CAPS - **DECLARES_METHOD** -> fun_random.gui.battle_results.pbs_helpers._CAPS.checkAny (Runtime class dictionary)
- fun_random.gui.battle_results.pbs_helpers._CAPS - **DECLARES_METHOD** -> fun_random.gui.battle_results.pbs_helpers._CAPS.get (Runtime class dictionary)
- fun_random.gui.battle_results.pbs_helpers._CAPS - **DECLARES_METHOD** -> fun_random.gui.battle_results.pbs_helpers._CAPS.check (Runtime class dictionary)
- fun_random.gui.battle_results.pbs_helpers._CAPS - **DECLARES_METHOD** -> fun_random.gui.battle_results.pbs_helpers._CAPS.checkAll (Runtime class dictionary)
- fun_random.gui.battle_results.pbs_helpers.FunRewardTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- fun_random.gui.battle_results.pbs_helpers.FunRewardTypes - **DECLARES_METHOD** -> fun_random.gui.battle_results.pbs_helpers.FunRewardTypes._member_type_ (Runtime class dictionary)
- fun_random.gui.battle_results.pbs_helpers.IFunRandomController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.battle_results.pbs_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.battle_results.pbs_helpers.IFunRandomController.IFunHiddenVehicles (Runtime class dictionary)
- fun_random.gui.battle_results.pbs_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.battle_results.pbs_helpers.IFunRandomController.IFunProgressions (Runtime class dictionary)
- fun_random.gui.battle_results.pbs_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.battle_results.pbs_helpers.IFunRandomController.IFunSubModesInfo (Runtime class dictionary)
- fun_random.gui.battle_results.pbs_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.battle_results.pbs_helpers.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.battle_results.pbs_helpers.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.pbs_helpers.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.battle_results.pbs_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.battle_results.pbs_helpers.IFunRandomController.IFunSubModesHolder (Runtime class dictionary)
- fun_random.gui.battle_results.pbs_helpers.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.pbs_helpers.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.battle_results.pbs_helpers.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.pbs_helpers.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.battle_results.pbs_helpers.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.pbs_helpers.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.battle_results.pbs_helpers.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.pbs_helpers.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.battle_results.pbs_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.battle_results.pbs_helpers.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.battle_results.pbs_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.battle_results.pbs_helpers.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.battle_results.pbs_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.battle_results.pbs_helpers.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.battle_results.pbs_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.battle_results.pbs_helpers.IFunRandomController.IFunSubscription (Runtime class dictionary)
- fun_random.gui.battle_results.pbs_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.battle_results.pbs_helpers.IFunRandomController.IFunSubSystem (Runtime class dictionary)
- fun_random.gui.battle_results.pbs_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.battle_results.pbs_helpers.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.battle_results.pbs_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.battle_results.pbs_helpers.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.battle_results.pbs_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.battle_results.pbs_helpers.IFunRandomController.IFunNotifications (Runtime class dictionary)
- fun_random.gui.battle_results.pbs_helpers.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.pbs_helpers.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.battle_results.pbs_helpers.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.battle_results.pbs_helpers.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.battle_results.pbs_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.gui.battle_results.pbs_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.battle_results.pbs_helpers.CurrenciesConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)