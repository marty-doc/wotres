# gui.game_control.wot_plus.utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.wot_plus.utils
- **Objects:** 81
- **Updated:** 2026-12-02 11:05:36

## Objects

### gui.game_control.wot_plus.utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/wot_plus/utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_BONUS_TYPE_TO_QUEUE_TYPE", 
    "BONUS_CAPS", 
    "IHangarGuiController", 
    "ISteamCompletionController", 
    "IWotPlusController", 
    "PREBATTLE_TYPE_TO_QUEUE_TYPE", 
    "ProBoostUtils", 
    "QUEUE_TYPE", 
    "WOT_PLUS_TIER_MAP", 
    "WotPlusTier", 
    "WotPlusTypeEnum", 
    "absolute_import", 
    "defaultdict", 
    "dependency", 
    "getAdditionalXPPromoData", 
    "getExcludedMapsPromoData", 
    "getMaxGoldReserveCapacityFromAllTiers", 
    "getPassiveCrewXPPerMinuteFromAllTiers", 
    "hasAdditionalXPPromoData", 
    "hasFreeDeluxeEquipDemountPromo", 
    "hasFreeEquipDemountPromo", 
    "shouldRedirectToSteamInfoPage", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.utils.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface

### gui.game_control.wot_plus.utils.BONUS_CAPS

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

**Additional Topics:** User Interface

### gui.game_control.wot_plus.utils.BONUS_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.BONUS_CAPS"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.utils.BONUS_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.BONUS_CAPS"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.utils.BONUS_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.BONUS_CAPS"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.utils.BONUS_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.BONUS_CAPS"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.utils.BONUS_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.BONUS_CAPS"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.utils.IHangarGuiController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.game_control.wot_plus.utils.IHangarGuiController.IHangarGuiDynamicEconomics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.game_control.wot_plus.utils.IHangarGuiController.IHangarGuiProvidersHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.game_control.wot_plus.utils.IHangarGuiController.IHangarGuiScaleformController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IHangarGuiController"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage

### gui.game_control.wot_plus.utils.IHangarGuiController.IHangarGuiSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### gui.game_control.wot_plus.utils.IHangarGuiController.currentGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.utils.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.game_control.wot_plus.utils.IHangarGuiController.dynamicEconomics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.utils.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.game_control.wot_plus.utils.IHangarGuiController.sfController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.utils.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.game_control.wot_plus.utils.ISteamCompletionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isAddEmailOverlayShown", 
    "isConfirmEmailOverlayAllowed", 
    "isLockNotificationManagerNeeded", 
    "isSteamAccount", 
    "setAddEmailOverlayShown", 
    "setConfirmEmailOverlayAllowed"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.ISteamCompletionController.isAddEmailOverlayShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.utils.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.ISteamCompletionController.isConfirmEmailOverlayAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.utils.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.ISteamCompletionController.isLockNotificationManagerNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.utils.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.game_control.wot_plus.utils.ISteamCompletionController.isSteamAccount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.utils.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.ISteamCompletionController.setAddEmailOverlayShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.ISteamCompletionController.setConfirmEmailOverlayAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAllowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus.utils.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.game_control.wot_plus.utils.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus.utils.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus.utils.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus.utils.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus.utils.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.game_control.wot_plus.utils.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.game_control.wot_plus.utils.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### gui.game_control.wot_plus.utils.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus.utils.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.utils.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Security and Validation

### gui.game_control.wot_plus.utils.ProBoostUtils

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_QUEUE_TYPE_TO_ARENA_BONUS_TYPES", 
    "isGameModeCompatibleForProBoost"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.utils.ProBoostUtils.isGameModeCompatibleForProBoost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.ProBoostUtils"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.game_control.wot_plus.utils.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.game_control.wot_plus.utils.WotPlusTier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CORE", 
    "NONE", 
    "PRO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.utils.WotPlusTypeEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CORE", 
    "NONE", 
    "PRO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.utils.WotPlusTypeEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.WotPlusTypeEnum"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.utils.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.wot_plus.utils.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.utils.defaultdict"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.utils.getAdditionalXPPromoData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.utils.getExcludedMapsPromoData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.utils.getMaxGoldReserveCapacityFromAllTiers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.utils.getPassiveCrewXPPerMinuteFromAllTiers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface

### gui.game_control.wot_plus.utils.hasAdditionalXPPromoData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.utils.hasFreeDeluxeEquipDemountPromo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.utils.hasFreeEquipDemountPromo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.utils.shouldRedirectToSteamInfoPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.utils.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.game_control.wot_plus.utils.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.game_control.wot_plus.utils.defaultdict - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.defaultdict.copy (Runtime class dictionary)
- gui.game_control.wot_plus.utils.WotPlusTier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.utils.ISteamCompletionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.wot_plus.utils.ISteamCompletionController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.ISteamCompletionController.setAddEmailOverlayShown (Runtime class dictionary)
- gui.game_control.wot_plus.utils.ISteamCompletionController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.ISteamCompletionController.setConfirmEmailOverlayAllowed (Runtime class dictionary)
- gui.game_control.wot_plus.utils.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.utils.ISteamCompletionController.isLockNotificationManagerNeeded (Runtime property descriptor)
- gui.game_control.wot_plus.utils.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.utils.ISteamCompletionController.isAddEmailOverlayShown (Runtime property descriptor)
- gui.game_control.wot_plus.utils.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.utils.ISteamCompletionController.isSteamAccount (Runtime property descriptor)
- gui.game_control.wot_plus.utils.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.utils.ISteamCompletionController.isConfirmEmailOverlayAllowed (Runtime property descriptor)
- gui.game_control.wot_plus.utils.BONUS_CAPS - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.BONUS_CAPS.init (Runtime class dictionary)
- gui.game_control.wot_plus.utils.BONUS_CAPS - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.BONUS_CAPS.checkAny (Runtime class dictionary)
- gui.game_control.wot_plus.utils.BONUS_CAPS - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.BONUS_CAPS.get (Runtime class dictionary)
- gui.game_control.wot_plus.utils.BONUS_CAPS - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.BONUS_CAPS.check (Runtime class dictionary)
- gui.game_control.wot_plus.utils.BONUS_CAPS - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.BONUS_CAPS.checkAll (Runtime class dictionary)
- gui.game_control.wot_plus.utils.WotPlusTypeEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.wot_plus.utils.WotPlusTypeEnum - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.WotPlusTypeEnum._member_type_ (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.wot_plus.utils.IHangarGuiController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IHangarGuiController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IHangarGuiController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IHangarGuiController - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.utils.IHangarGuiController.sfController (Runtime property descriptor)
- gui.game_control.wot_plus.utils.IHangarGuiController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IHangarGuiController - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.utils.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.game_control.wot_plus.utils.IHangarGuiController - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.utils.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.game_control.wot_plus.utils.ProBoostUtils - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.utils.ProBoostUtils - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.ProBoostUtils.isGameModeCompatibleForProBoost (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.getState (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.getTier (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.game_control.wot_plus.utils.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.utils.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.game_control.wot_plus.utils - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.wot_plus.utils - **IMPORTS** -> typing (Runtime module namespace reference)