# gui.battle_results.components.personal

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.battle_results.components.personal
- **Objects:** 350
- **Updated:** 2026-12-02 11:04:28

## Objects

### gui.battle_results.components.personal

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/components/personal.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 81, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "ARENA_GUI_TYPE", 
    "ATTACK_REASON", 
    "ATTACK_REASON_INDICES", 
    "AllyTeamBaseDetailBlock", 
    "ArmorUsingDetailsBlock", 
    "AssistDetailsBlock", 
    "BATTLE_RESULTS", 
    "BigWorld", 
    "CRIT_MASK_SUB_TYPES", 
    "CommendationsReceived", 
    "CritsDetailsBlock", 
    "DEATH_REASON_ALIVE", 
    "DamageDetailsBlock", 
    "DetailsPlayerNameBlock", 
    "DynamicPremiumState", 
    "EnemyDetailsBlock", 
    "EnemyTeamBaseDetailBlock", 
    "EpicVehicleBlock", 
    "EpicVehicleNamesBlock", 
    "EpicVehiclesBlock", 
    "IBattleResultsService", 
    "IItemsCache", 
    "ILobbyContext", 
    "IsTeamKillerFlag", 
    "KillerPlayerNameBlock", 
    "LOG_ERROR", 
    "NO_OWNER_DEATH_REASON_IDS", 
    "PREMIUM_TYPE", 
    "PersonalAccountDBID", 
    "PersonalPlayerNameBlock", 
    "PersonalVehicleBlock", 
    "PersonalVehicleNamesBlock", 
    "PersonalVehicleTypeIconsBlock", 
    "PersonalVehiclesBlock", 
    "PlayerNoClanFlag", 
    "PlayerRank", 
    "PremiumAccountFlag", 
    "PremiumInfoBlock", 
    "PremiumPlusFlag", 
    "R", 
    "RES_ICONS", 
    "STORE_CONSTANTS", 
    "StunDataFlag", 
    "StunDetailsBlock", 
    "TOOLTIPS", 
    "TeamBaseDetailsBlock", 
    "TotalEfficiencyDetailsBlock", 
    "TotalEfficiencyDetailsHeader", 
    "TotalPersonalAchievementsBlock", 
    "_DetailsBlock", 
    "_UNDEFINED_EFFICIENCY_VALUE", 
    "_logger", 
    "backport", 
    "base", 
    "ceil", 
    "dependency", 
    "fillKillerInfoBlock", 
    "getAccountStatusToBRPS", 
    "getIconShopPath", 
    "getNationLessName", 
    "getSmallIconPath", 
    "getTypeBigIconPath", 
    "i18n", 
    "icons", 
    "isWotPlusBonusEnabledInConfig", 
    "logging", 
    "makeTooltip", 
    "numbers", 
    "premacc_helpers", 
    "random", 
    "shared", 
    "style", 
    "text_styles", 
    "time_utils"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.ARENA_BONUS_TYPE_CAPS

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.ARENA_BONUS_TYPE_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.ARENA_BONUS_TYPE_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.ARENA_BONUS_TYPE_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.ARENA_BONUS_TYPE_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.ARENA_BONUS_TYPE_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.ARENA_GUI_TYPE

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.AllyTeamBaseDetailBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "captureNames", 
    "captureTotalItems", 
    "captureValues", 
    "defenceNames", 
    "defenceTotalItems", 
    "defenceValues", 
    "isEnemyBase", 
    "label"
  ], 
  "bases": [
    "gui.battle_results.components.personal.TeamBaseDetailsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.AllyTeamBaseDetailBlock.captureNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.AllyTeamBaseDetailBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.AllyTeamBaseDetailBlock.captureTotalItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.AllyTeamBaseDetailBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.AllyTeamBaseDetailBlock.captureValues

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.AllyTeamBaseDetailBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.AllyTeamBaseDetailBlock.defenceNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.AllyTeamBaseDetailBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.AllyTeamBaseDetailBlock.defenceTotalItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.AllyTeamBaseDetailBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.AllyTeamBaseDetailBlock.defenceValues

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.AllyTeamBaseDetailBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.AllyTeamBaseDetailBlock.isEnemyBase

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.AllyTeamBaseDetailBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.AllyTeamBaseDetailBlock.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.AllyTeamBaseDetailBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.ArmorUsingDetailsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "armorNames", 
    "armorValues", 
    "setRecord", 
    "usedArmorCount"
  ], 
  "bases": [
    "gui.battle_results.components.personal._DetailsBlock"
  ]
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.ArmorUsingDetailsBlock.armorNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.ArmorUsingDetailsBlock"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.ArmorUsingDetailsBlock.armorValues

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.ArmorUsingDetailsBlock"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.ArmorUsingDetailsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ArmorUsingDetailsBlock"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.ArmorUsingDetailsBlock.usedArmorCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.ArmorUsingDetailsBlock"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.AssistDetailsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "damageAssisted", 
    "damageAssistedNames", 
    "damageAssistedValues", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.personal._DetailsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.AssistDetailsBlock.damageAssisted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.AssistDetailsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.AssistDetailsBlock.damageAssistedNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.AssistDetailsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.AssistDetailsBlock.damageAssistedValues

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.AssistDetailsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.AssistDetailsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.AssistDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.BATTLE_RESULTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 529, 
  "attribute_names": [
    "ALLVEHICLES", 
    "BATTLERATING_TOOLTIP_BETTER_BODY", 
    "BATTLERATING_TOOLTIP_BETTER_HEADER", 
    "BATTLERATING_TOOLTIP_USUAL_BODY", 
    "BATTLERATING_TOOLTIP_USUAL_HEADER", 
    "BATTLERATING_TOOLTIP_WORSE_BODY", 
    "BATTLERATING_TOOLTIP_WORSE_HEADER", 
    "BATTLERESULT_BATTLERATING_BETTER_HEADER", 
    "BATTLERESULT_BATTLERATING_NONE_HEADER", 
    "BATTLERESULT_BATTLERATING_USUAL_HEADER", 
    "BATTLERESULT_BATTLERATING_WORSE_HEADER", 
    "BATTLERESULT_COMP7LIGHT_TEAM_PRESTIGEPOINTS_BODY", 
    "BATTLERESULT_COMP7LIGHT_TEAM_PRESTIGEPOINTS_HEADER", 
    "BATTLERESULT_NAVIGATION_BATTLERESULTS", 
    "BATTLERESULT_NAVIGATION_FINANCIALREPORT", 
    "BATTLERESULT_NAVIGATION_MISSIONSPROGRESS", 
    "BATTLERESULT_NAVIGATION_TEAMEFFICIENCY", 
    "BATTLERESULT_TEAM_PRESTIGEPOINTS_BODY", 
    "BATTLERESULT_TEAM_PRESTIGEPOINTS_HEADER", 
    "COMMON_ARENA_FULLNAME", 
    "COMMON_ARENA_NAMEANDMODE", 
    "COMMON_BATTLEEFFICIENCYWITHOUTOREDERS_TITLE", 
    "COMMON_BATTLEEFFICIENCYWITHSKILLS_TITLE", 
    "COMMON_BATTLEEFFICIENCY_ALLIES", 
    "COMMON_BATTLEEFFICIENCY_ALLYBASE", 
    "COMMON_BATTLEEFFICIENCY_BASECAPTURE", 
    "COMMON_BATTLEEFFICIENCY_BASES", 
    "COMMON_BATTLEEFFICIENCY_ENEMYBASE", 
    "COMMON_BATTLEEFFICIENCY_NEUTRALBASE", 
    "COMMON_BATTLEEFFICIENCY_NOEFFICIENCY", 
    "COMMON_BATTLEEFFICIENCY_NONE", 
    "COMMON_BATTLEEFFICIENCY_TECHNIQUE", 
    "COMMON_BATTLEEFFICIENCY_TITLE", 
    "COMMON_BATTLEEFFICIENCY_UPPERCASED_TITLE", 
    "COMMON_BATTLETYPE_SORTIE", 
    "COMMON_CLANABBREV", 
    "COMMON_CREWMEMBER_DESCRIPTION", 
    "COMMON_CREWMEMBER_NEWSKILL", 
    "COMMON_DETAILS_BUYPREMIUMBTN", 
    "COMMON_DETAILS_CREDITSTITLE", 
    "COMMON_DETAILS_CRYSTAL", 
    "COMMON_DETAILS_GETPREMBTN", 
    "COMMON_DETAILS_NOPREMTITLE", 
    "COMMON_DETAILS_PREMIUMADVERTISING_BONUS", 
    "COMMON_DETAILS_PREMIUMADVERTISING_CREDITS", 
    "COMMON_DETAILS_PREMIUMPLUS_BONUS", 
    "COMMON_DETAILS_PREMIUMPLUS_CREDITS", 
    "COMMON_DETAILS_PREMIUMPLUS_PREMIUM", 
    "COMMON_DETAILS_PREMIUMPLUS_QUESTS", 
    "COMMON_DETAILS_PREMIUMPLUS_SQUAD", 
    "COMMON_DETAILS_PREMTITLE", 
    "COMMON_DETAILS_XPTITLE", 
    "COMMON_DETAILS_XPTITLESQUAD", 
    "COMMON_FITTING_PURCHASE", 
    "COMMON_FITTING_RESEARCH", 
    "COMMON_MAINFINISHREASONTITLE", 
    "COMMON_MISSIONS_NOPROGRESS_BUTTON", 
    "COMMON_MISSIONS_NOPROGRESS_DESCRIPTION", 
    "COMMON_MISSIONS_NOPROGRESS_HEADER", 
    "COMMON_NEWSKILLPREDICTION", 
    "COMMON_NOINCOME_ALERT_TEXT", 
    "COMMON_NOINCOME_ALERT_TITLE", 
    "COMMON_NOPROGRESS", 
    "COMMON_OVERTIMEFINISHREASONTITLE", 
    "COMMON_PLAYER_NAMEWITHCLAN", 
    "COMMON_PLUSBONUS_BONUSLEFTADDITIONALTEXT", 
    "COMMON_PLUSBONUS_EARNEDMESSAGE", 
    "COMMON_PLUSBONUS_EARNINGSINFORMATION", 
    "COMMON_PLUSBONUS_PREMIUMPLUSADD", 
    "COMMON_PLUSBONUS_WOTPLUS", 
    "COMMON_PLUSBONUS_WOTPREMIUM", 
    "COMMON_PLUSBONUS_YOUROCK", 
    "COMMON_PREMIUMBONUS", 
    "COMMON_PREMIUMBONUS_APPLIEDBONUS", 
    "COMMON_PREMIUMBONUS_APPLYBONUSBTN", 
    "COMMON_PREMIUMBONUS_BONUSLEFT", 
    "COMMON_PREMIUMBONUS_BONUSMULTIPLIER", 
    "COMMON_PREMIUMBONUS_DESCRIPTION", 
    "COMMON_PREMIUMBONUS_EARNMORE", 
    "COMMON_PREMIUMBONUS_EXPIREDBATTLERESULT", 
    "COMMON_PREMIUMBONUS_ISXPTOTMENDISABLED", 
    "COMMON_PREMIUMBONUS_ISXPTOTMENDISABLEDWITHINFO", 
    "COMMON_PREMIUMBONUS_ISXPTOTMENENABLED", 
    "COMMON_PREMIUMBONUS_ISXPTOTMENENABLEDWITHINFO", 
    "COMMON_PREMIUMBONUS_RULE", 
    "COMMON_PREMIUMBONUS_TANKMENSTATECHANGED", 
    "COMMON_PREMIUMBONUS_TANKMENSTATECHANGEDWITHINFO", 
    "COMMON_PREMIUMBONUS_TANKSTATECHANGED", 
    "COMMON_PREMIUMBONUS_TANKSTATECHANGEDWITHINFO", 
    "COMMON_PREMIUMBONUS_UNAVAILABLE", 
    "COMMON_PROGRESSTITLE", 
    "COMMON_QUESTS_NOPROGRESS", 
    "COMMON_RESEARCHPREDICTION", 
    "COMMON_RESULTSSHAREBTN", 
    "COMMON_STARTTIME", 
    "COMMON_TOOLTIP_ARMOR_DESCRIPTION", 
    "COMMON_TOOLTIP_ARMOR_HEADER", 
    "COMMON_TOOLTIP_ARMOR_PART1", 
    "COMMON_TOOLTIP_ARMOR_PART2", 
    "COMMON_TOOLTIP_ARMOR_PART3", 
    "COMMON_TOOLTIP_ASSIST_DESCRIPTION", 
    "COMMON_TOOLTIP_ASSIST_HEADER", 
    "COMMON_TOOLTIP_ASSIST_PART1", 
    "COMMON_TOOLTIP_ASSIST_PART2", 
    "COMMON_TOOLTIP_ASSIST_TOTAL", 
    "COMMON_TOOLTIP_CAPTURE_DESCRIPTION", 
    "COMMON_TOOLTIP_CAPTURE_HEADER", 
    "COMMON_TOOLTIP_CAPTURE_TOTALPOINTS", 
    "COMMON_TOOLTIP_COUNTER", 
    "COMMON_TOOLTIP_COUNTER_FORENEMY", 
    "COMMON_TOOLTIP_COUNTER_NOITEMS", 
    "COMMON_TOOLTIP_CRITS_CRITDAMAGE", 
    "COMMON_TOOLTIP_CRITS_CRITDESTRUCTION", 
    "COMMON_TOOLTIP_CRITS_CRITWOUND", 
    "COMMON_TOOLTIP_CRITS_DESCRIPTION", 
    "COMMON_TOOLTIP_CRITS_HEADER", 
    "COMMON_TOOLTIP_CRITS_TOTAL", 
    "COMMON_TOOLTIP_DAMAGE_DESCRIPTION", 
    "COMMON_TOOLTIP_DAMAGE_HEADER", 
    "COMMON_TOOLTIP_DAMAGE_PART1", 
    "COMMON_TOOLTIP_DAMAGE_PART2", 
    "COMMON_TOOLTIP_DEFENCE_DESCRIPTION", 
    "COMMON_TOOLTIP_DEFENCE_HEADER", 
    "COMMON_TOOLTIP_DEFENCE_TOTALPOINTS", 
    "COMMON_TOOLTIP_KILL0_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL1_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL2_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL3_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL4_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL5_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL6_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL7_DESCRIPTION", 
    "COMMON_TOOLTIP_KILLCOMMON_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL_HEADER", 
    "COMMON_TOOLTIP_PARAMS_VAL", 
    "COMMON_TOOLTIP_PARAMS_VAL_SECONDS", 
    "COMMON_TOOLTIP_SPOTTED_DESCRIPTION", 
    "COMMON_TOOLTIP_SPOTTED_HEADER", 
    "COMMON_TOOLTIP_STUN_DESCRIPTION", 
    "COMMON_TOOLTIP_STUN_HEADER", 
    "COMMON_TOOLTIP_STUN_PART1", 
    "COMMON_TOOLTIP_STUN_PART2", 
    "COMMON_TOOLTIP_STUN_PART3", 
    "COMMON_TOOLTIP_TEAMKILL0_DESCRIPTION", 
    "COMMON_TOOLTIP_TEAMKILL1_DESCRIPTION", 
    "COMMON_TOOLTIP_TEAMKILL2_DESCRIPTION", 
    "COMMON_TOOLTIP_TEAMKILL3_DESCRIPTION", 
    "COMMON_TOOLTIP_TEAMKILL4_DESCRIPTION", 
    "COMMON_TOOLTIP_TEAMKILL5_DESCRIPTION", 
    "COMMON_TOOLTIP_TEAMKILL_1_DESCRIPTION", 
    "COMMON_TOOLTIP_TEAMKILL_HEADER", 
    "COMMON_TOOLTIP_XPTITLESQUAD", 
    "COMMON_TOTALTOOLTIP_ARMOR_PART1", 
    "COMMON_TOTALTOOLTIP_ARMOR_PART2", 
    "COMMON_TOTALTOOLTIP_ARMOR_PART3", 
    "COMMON_TOTALTOOLTIP_ASSIST_PART1", 
    "COMMON_TOTALTOOLTIP_ASSIST_PART2", 
    "COMMON_TOTALTOOLTIP_ASSIST_TOTAL", 
    "COMMON_TOTALTOOLTIP_DAMAGE_PART1", 
    "COMMON_TOTALTOOLTIP_DAMAGE_PART2", 
    "COMMON_TOTALTOOLTIP_STUN_PART1", 
    "COMMON_TOTALTOOLTIP_STUN_PART2", 
    "COMMON_TOTALTOOLTIP_STUN_PART3", 
    "COMMON_VEHICLESTATE_ALIVE", 
    "COMMON_VEHICLESTATE_DEAD0", 
    "COMMON_VEHICLESTATE_DEAD0_WITH_KILLERNAME", 
    "COMMON_VEHICLESTATE_DEAD0_WITH_KILLERNAME_AND_CLAN", 
    "COMMON_VEHICLESTATE_DEAD1", 
    "COMMON_VEHICLESTATE_DEAD12", 
    "COMMON_VEHICLESTATE_DEAD13", 
    "COMMON_VEHICLESTATE_DEAD1_WITH_KILLERNAME", 
    "COMMON_VEHICLESTATE_DEAD1_WITH_KILLERNAME_AND_CLAN", 
    "COMMON_VEHICLESTATE_DEAD2", 
    "COMMON_VEHICLESTATE_DEAD27", 
    "COMMON_VEHICLESTATE_DEAD29", 
    "COMMON_VEHICLESTATE_DEAD2_WITH_KILLERNAME", 
    "COMMON_VEHICLESTATE_DEAD2_WITH_KILLERNAME_AND_CLAN", 
    "COMMON_VEHICLESTATE_DEAD3", 
    "COMMON_VEHICLESTATE_DEAD30", 
    "COMMON_VEHICLESTATE_DEAD30_WITH_KILLERNAME", 
    "COMMON_VEHICLESTATE_DEAD30_WITH_KILLERNAME_AND_CLAN", 
    "COMMON_VEHICLESTATE_DEAD35", 
    "COMMON_VEHICLESTATE_DEAD3_WITH_KILLERNAME", 
    "COMMON_VEHICLESTATE_DEAD3_WITH_KILLERNAME_AND_CLAN", 
    "COMMON_VEHICLESTATE_DEAD4", 
    "COMMON_VEHICLESTATE_DEAD5", 
    "COMMON_VEHICLESTATE_DEAD5_WITH_KILLERNAME", 
    "COMMON_VEHICLESTATE_DEAD5_WITH_KILLERNAME_AND_CLAN", 
    "COMMON_VEHICLESTATE_DEAD6", 
    "COMMON_VEHICLESTATE_DEAD7", 
    "COMMON_VEHICLESTATE_DEAD7_WITH_KILLERNAME", 
    "COMMON_VEHICLESTATE_DEAD7_WITH_KILLERNAME_AND_CLAN", 
    "COMMON_VEHICLESTATE_DEAD_ENUM", 
    "COMMON_VEHICLESTATE_PREMATURELEAVE", 
    "COMMON_VEHICLESTATE_VICTORY", 
    "COMMON_VEHICLE_DETAILS", 
    "COMMON_VEHICLE_PURCHASE", 
    "COMMON_VEHICLE_RESEARCH", 
    "COMMON_WOTPLUSBONUS_BONUSLEFT", 
    "COMMON_XPMULTIPLIERSIGN", 
    "COMMS_LIKES_PBS_TEXT_01", 
    "COMMS_LIKES_PBS_TOOLTIP_BODY", 
    "COMMS_LIKES_PBS_TOOLTIP_BODYSINGLE", 
    "COMMS_LIKES_PBS_TOOLTIP_HEADER", 
    "CONDITIONS_TYPE_AND", 
    "CONDITIONS_TYPE_OR", 
    "CUSTOMIZATIONPROGRESS_AWARD_NEWLEVEL", 
    "CUSTOMIZATIONPROGRESS_AWARD_RECEIVED", 
    "CUSTOMIZATIONPROGRESS_DESCR", 
    "CYBERSPORT_BTNTOTEAMPROFILE", 
    "CYBERSPORT_POINTS", 
    "CYBERSPORT_STATUS_LOSE", 
    "CYBERSPORT_STATUS_TIE", 
    "CYBERSPORT_STATUS_WIN", 
    "DETAILS_CALCULATIONS_ADDITIONALBONUS", 
    "DETAILS_CALCULATIONS_AOGASFACTOR", 
    "DETAILS_CALCULATIONS_AUTOBOOSTERS", 
    "DETAILS_CALCULATIONS_AUTOEQUIP", 
    "DETAILS_CALCULATIONS_AUTOLOAD", 
    "DETAILS_CALCULATIONS_AUTOREPAIR", 
    "DETAILS_CALCULATIONS_AUTORESUPPLY", 
    "DETAILS_CALCULATIONS_BASE", 
    "DETAILS_CALCULATIONS_BATTLEPAYMENTS", 
    "DETAILS_CALCULATIONS_BOOSTERS", 
    "DETAILS_CALCULATIONS_CRYSTAL_EVENTS", 
    "DETAILS_CALCULATIONS_CRYSTAL_TOTAL", 
    "DETAILS_CALCULATIONS_ENUM", 
    "DETAILS_CALCULATIONS_EVENT", 
    "DETAILS_CALCULATIONS_FAIRPLAYVIOLATION_AFK", 
    "DETAILS_CALCULATIONS_FAIRPLAYVIOLATION_COMP7_DESERTER", 
    "DETAILS_CALCULATIONS_FAIRPLAYVIOLATION_COMP7_LIGHT_DESERTER", 
    "DETAILS_CALCULATIONS_FAIRPLAYVIOLATION_DESERTER", 
    "DETAILS_CALCULATIONS_FAIRPLAYVIOLATION_EPIC_DESERTER", 
    "DETAILS_CALCULATIONS_FAIRPLAYVIOLATION_EVENT_AFK", 
    "DETAILS_CALCULATIONS_FAIRPLAYVIOLATION_EVENT_DESERTER", 
    "DETAILS_CALCULATIONS_FAIRPLAYVIOLATION_SUICIDE", 
    "DETAILS_CALCULATIONS_FIRSTWIN", 
    "DETAILS_CALCULATIONS_FORTORDER", 
    "DETAILS_CALCULATIONS_FRIENDLYFIRECOMPENSATION", 
    "DETAILS_CALCULATIONS_FRIENDLYFIREPENALTY", 
    "DETAILS_CALCULATIONS_FRIENDLYFIRERANKEDXPPENALTY", 
    "DETAILS_CALCULATIONS_HEAVYTRUCKS", 
    "DETAILS_CALCULATIONS_IGRBONUS", 
    "DETAILS_CALCULATIONS_IGRBONUS_SIMPLELABEL", 
    "DETAILS_CALCULATIONS_INTERMEDIATETOTAL", 
    "DETAILS_CALCULATIONS_MANAGEABLEXPBONUS", 
    "DETAILS_CALCULATIONS_MAXIMUM", 
    "DETAILS_CALCULATIONS_MILITARYMANEUVERS", 
    "DETAILS_CALCULATIONS_MULTIPLIERINFO_BODY", 
    "DETAILS_CALCULATIONS_MULTIPLIERINFO_HEADER", 
    "DETAILS_CALCULATIONS_MULTIPLIERINFO_VEHICLESEPARATOR", 
    "DETAILS_CALCULATIONS_NOPENALTY", 
    "DETAILS_CALCULATIONS_PETCREDITS_FULLLABEL", 
    "DETAILS_CALCULATIONS_PETCREDITS_SIMPLELABEL", 
    "DETAILS_CALCULATIONS_PETXP_FULLLABEL", 
    "DETAILS_CALCULATIONS_PETXP_SIMPLELABEL", 
    "DETAILS_CALCULATIONS_PIGGYBANKINFO", 
    "DETAILS_CALCULATIONS_PLAYERRANKXP", 
    "DETAILS_CALCULATIONS_PREMIUMVEHICLEXP", 
    "DETAILS_CALCULATIONS_REFERRALBONUS", 
    "DETAILS_CALCULATIONS_REFERRALBONUS_FULLLABEL", 
    "DETAILS_CALCULATIONS_REFERRALBONUS_SIMPLELABEL", 
    "DETAILS_CALCULATIONS_SQUADBONUS", 
    "DETAILS_CALCULATIONS_SQUADXP", 
    "DETAILS_CALCULATIONS_SQUADXPPENALTY", 
    "DETAILS_CALCULATIONS_SQUAD_RESTRICTIONS_TITLE", 
    "DETAILS_CALCULATIONS_TACTICALTRAINING", 
    "DETAILS_CALCULATIONS_TITLE_BASE", 
    "DETAILS_CALCULATIONS_TITLE_EXPENSES", 
    "DETAILS_CALCULATIONS_TITLE_TOTAL", 
    "DETAILS_CALCULATIONS_TOTAL", 
    "DETAILS_CALCULATIONS_WOTPLUS", 
    "DETAILS_CALCULATIONS_WOTPLUSBONUS", 
    "DETAILS_CALCULATIONS_WOTPLUSPROBOOST", 
    "DETAILS_CALCULATIONS_XPRECORD", 
    "DETAILS_CALCULATIONS_XPRECORDSIMPLE", 
    "DETAILS_CREDITS", 
    "DETAILS_CRYSTAL", 
    "DETAILS_NOPREM", 
    "DETAILS_PREM", 
    "DETAILS_PREMPLUS", 
    "DETAILS_RESOURCE", 
    "DETAILS_STATS", 
    "DETAILS_TIME", 
    "DETAILS_TIME_EPIC", 
    "DETAILS_TIME_LBL_ARENACREATETIMEONLYSTR", 
    "DETAILS_TIME_LBL_BASESCAPTURED", 
    "DETAILS_TIME_LBL_DURATION", 
    "DETAILS_TIME_LBL_ENUM", 
    "DETAILS_TIME_LBL_OBJECTIVESDESTROYED", 
    "DETAILS_TIME_LBL_OBJECTIVESREACHED", 
    "DETAILS_TIME_LBL_PLAYERKILLED", 
    "DETAILS_TIME_VALUE", 
    "DETAILS_TIME_VAL_NO", 
    "DETAILS_TIME_VAL_YES", 
    "DETAILS_XP", 
    "DETAILS_XP_ABBR", 
    "EXTERMINATIONVICTORY_ALLIES", 
    "EXTERMINATIONVICTORY_ENEMIES", 
    "FALLOUT_CLASSIC_LOSE_CAP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.BATTLE_RESULTS.getDetailsCalculation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.BATTLE_RESULTS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.BATTLE_RESULTS.getDetailsTimeLbl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.BATTLE_RESULTS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.BATTLE_RESULTS.getTeamStatsInfotipBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.BATTLE_RESULTS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.BATTLE_RESULTS.getTeamStatsInfotipHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.BATTLE_RESULTS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.BATTLE_RESULTS.getTeamStatsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.BATTLE_RESULTS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.BATTLE_RESULTS.getVehicleDeadState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, intType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.BATTLE_RESULTS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.personal.CommendationsReceived

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.CommendationsReceived._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.CommendationsReceived"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.CritsDetailsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "criticalDevices", 
    "critsCount", 
    "destroyedDevices", 
    "destroyedTankmen", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.personal._DetailsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.CritsDetailsBlock.criticalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.CritsDetailsBlock"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Damage and Destruction, Entities and Components

### gui.battle_results.components.personal.CritsDetailsBlock.critsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.CritsDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.CritsDetailsBlock.destroyedDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.CritsDetailsBlock"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Damage and Destruction, Entities and Components

### gui.battle_results.components.personal.CritsDetailsBlock.destroyedTankmen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.CritsDetailsBlock"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.CritsDetailsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.CritsDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.DEATH_REASON_ALIVE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.DetailsPlayerNameBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "clanLabel", 
    "fakeNameLabel", 
    "fullNameLabel", 
    "realNameLabel", 
    "regionLabel"
  ], 
  "bases": [
    "gui.battle_results.components.shared.PlayerNameBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.DetailsPlayerNameBlock.clanLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.DetailsPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.DetailsPlayerNameBlock.fakeNameLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.DetailsPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.DetailsPlayerNameBlock.fullNameLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.DetailsPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.DetailsPlayerNameBlock.realNameLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.DetailsPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.DetailsPlayerNameBlock.regionLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.DetailsPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.DynamicPremiumState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_DynamicPremiumState__arenaUniqueID", 
    "_DynamicPremiumState__battleResults", 
    "_DynamicPremiumState__creditsDiff", 
    "_DynamicPremiumState__getIsApplied", 
    "_DynamicPremiumState__hasXpBonusInBonusCaps", 
    "_DynamicPremiumState__hasXpInBonusCaps", 
    "_DynamicPremiumState__postBattlePremiumPlus", 
    "_DynamicPremiumState__xpDiff", 
    "getVO", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.personal.DynamicPremiumState._DynamicPremiumState__getIsApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.DynamicPremiumState"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.personal.DynamicPremiumState.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.DynamicPremiumState"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.personal.DynamicPremiumState.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.DynamicPremiumState"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.personal.IBattleResultsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.personal.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.personal.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.personal.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.personal.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.personal.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.personal.IItemsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.personal.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.personal.IsTeamKillerFlag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.IsTeamKillerFlag._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.IsTeamKillerFlag"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.KillerPlayerNameBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_KillerPlayerNameBlock__getFakeNameLabel", 
    "_KillerPlayerNameBlock__setKillerInfo", 
    "clanLabel", 
    "fakeNameLabel", 
    "fullNameLabel", 
    "killerID", 
    "realNameLabel", 
    "regionLabel", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.shared.PlayerNameBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.KillerPlayerNameBlock._KillerPlayerNameBlock__getFakeNameLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, killerInfo, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.KillerPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.KillerPlayerNameBlock._KillerPlayerNameBlock__setKillerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, killerInfo, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.KillerPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.KillerPlayerNameBlock.clanLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.KillerPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.KillerPlayerNameBlock.fakeNameLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.KillerPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.KillerPlayerNameBlock.fullNameLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.KillerPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.KillerPlayerNameBlock.realNameLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.KillerPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.KillerPlayerNameBlock.regionLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.KillerPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.KillerPlayerNameBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.KillerPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.PersonalAccountDBID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.PersonalAccountDBID._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.PersonalAccountDBID"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.PersonalPlayerNameBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clanLabel", 
    "fakeNameLabel", 
    "fullNameLabel", 
    "realNameLabel", 
    "regionLabel", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.shared.PlayerNameBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.PersonalPlayerNameBlock.clanLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.PersonalPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.PersonalPlayerNameBlock.fakeNameLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.PersonalPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.PersonalPlayerNameBlock.fullNameLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.PersonalPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.PersonalPlayerNameBlock.realNameLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.PersonalPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.PersonalPlayerNameBlock.regionLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.PersonalPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.PersonalPlayerNameBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.PersonalPlayerNameBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.PersonalVehicleNamesBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.personal.PersonalVehicleNamesBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.PersonalVehicleNamesBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.personal.PlayerNoClanFlag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.PlayerNoClanFlag._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.PlayerNoClanFlag"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.PlayerRank

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.PlayerRank._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.PlayerRank"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.PremiumAccountFlag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.personal.PremiumAccountFlag._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.PremiumAccountFlag"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.personal.PremiumInfoBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_PremiumInfoBlock__adsCase", 
    "_PremiumInfoBlock__allPremiumPlusCases", 
    "_PremiumInfoBlock__canUpgradeToBasic", 
    "_PremiumInfoBlock__canUpgradeToPlus", 
    "_PremiumInfoBlock__creditsDiff", 
    "_PremiumInfoBlock__epicPremiumPlusCases", 
    "_PremiumInfoBlock__itemsCache", 
    "_PremiumInfoBlock__lobbyContext", 
    "_PremiumInfoBlock__setPremiumBonusData", 
    "_PremiumInfoBlock__xpDiff", 
    "availableCases", 
    "availableEpicCases", 
    "backgroundIcon", 
    "case", 
    "creditsPremiumBonusStr", 
    "getVO", 
    "inBattleQueue", 
    "isGetPremium", 
    "isUpgradeToPremiumPlus", 
    "premiumBonusStr", 
    "setRecord", 
    "visibleDetailsBtn", 
    "xpPremiumBonusStr"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.personal.PremiumInfoBlock._PremiumInfoBlock__setPremiumBonusData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.PremiumInfoBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.personal.PremiumInfoBlock.backgroundIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.PremiumInfoBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.personal.PremiumInfoBlock.creditsPremiumBonusStr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.PremiumInfoBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.personal.PremiumInfoBlock.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.PremiumInfoBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.personal.PremiumInfoBlock.inBattleQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.PremiumInfoBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.battle_results.components.personal.PremiumInfoBlock.isGetPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.PremiumInfoBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.personal.PremiumInfoBlock.isUpgradeToPremiumPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.PremiumInfoBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.personal.PremiumInfoBlock.premiumBonusStr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.PremiumInfoBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.personal.PremiumInfoBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.PremiumInfoBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.personal.PremiumInfoBlock.visibleDetailsBtn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.PremiumInfoBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.personal.PremiumInfoBlock.xpPremiumBonusStr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.PremiumInfoBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.personal.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, File System and Packages

### gui.battle_results.components.personal.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, File System and Packages

### gui.battle_results.components.personal.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, File System and Packages

### gui.battle_results.components.personal.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, File System and Packages

### gui.battle_results.components.personal.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.battle_results.components.personal.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.personal.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.battle_results.components.personal.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.personal.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.personal.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.personal.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.personal.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.personal.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.personal.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.personal.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.personal.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.personal.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.personal.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.personal.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.personal.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.personal.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.personal.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.personal.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, File System and Packages

### gui.battle_results.components.personal.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.battle_results.components.personal.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.battle_results.components.personal.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.battle_results.components.personal.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.battle_results.components.personal.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.personal.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.personal.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.personal.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.personal.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.personal.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.personal.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.personal.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.personal.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

### gui.battle_results.components.personal.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.personal.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.personal.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.personal.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.personal.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.personal.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.personal.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.personal.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.personal.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.RES_ICONS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.personal.StunDataFlag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.StunDataFlag._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.StunDataFlag"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.StunDetailsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "setRecord", 
    "stunDuration", 
    "stunNames", 
    "stunNum", 
    "stunValues"
  ], 
  "bases": [
    "gui.battle_results.components.personal._DetailsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.StunDetailsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.StunDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.StunDetailsBlock.stunDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.StunDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.StunDetailsBlock.stunNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.StunDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.StunDetailsBlock.stunNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.StunDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.StunDetailsBlock.stunValues

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.StunDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.battle_results.components.personal.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.personal.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.personal.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.personal.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.personal.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.personal.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.personal.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.personal.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.personal.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.personal.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TOOLTIPS"
}

### gui.battle_results.components.personal.TeamBaseDetailsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_showCapturePoints", 
    "_showDefencePoints", 
    "captureNames", 
    "captureTotalItems", 
    "captureValues", 
    "defenceNames", 
    "defenceTotalItems", 
    "defenceValues", 
    "isEnemyBase", 
    "label", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TeamBaseDetailsBlock.captureNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.TeamBaseDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TeamBaseDetailsBlock.captureTotalItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.TeamBaseDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TeamBaseDetailsBlock.captureValues

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.TeamBaseDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TeamBaseDetailsBlock.defenceNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.TeamBaseDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TeamBaseDetailsBlock.defenceTotalItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.TeamBaseDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TeamBaseDetailsBlock.defenceValues

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.TeamBaseDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TeamBaseDetailsBlock.isEnemyBase

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.TeamBaseDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TeamBaseDetailsBlock.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.TeamBaseDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TeamBaseDetailsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TeamBaseDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TotalEfficiencyDetailsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TotalEfficiencyDetailsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TotalEfficiencyDetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TotalEfficiencyDetailsHeader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_TotalEfficiencyDetailsHeader__formatter", 
    "_TotalEfficiencyDetailsHeader__makeEfficiencyHeaderTooltip", 
    "criticalDamages", 
    "criticalDamagesTooltip", 
    "damageAssisted", 
    "damageAssistedStun", 
    "damageAssistedStunTooltip", 
    "damageAssistedTooltip", 
    "damageBlockedByArmor", 
    "damageBlockedTooltip", 
    "damageDealt", 
    "damageDealtTooltip", 
    "hasEfficencyStats", 
    "kills", 
    "killsTooltip", 
    "setRecord", 
    "spotted", 
    "spottedTooltip"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TotalEfficiencyDetailsHeader._TotalEfficiencyDetailsHeader__formatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TotalEfficiencyDetailsHeader"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TotalEfficiencyDetailsHeader._TotalEfficiencyDetailsHeader__makeEfficiencyHeaderTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TotalEfficiencyDetailsHeader"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.criticalDamages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.TotalEfficiencyDetailsHeader"
}

**Additional Topics:** Damage and Destruction, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.criticalDamagesTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.TotalEfficiencyDetailsHeader"
}

**Additional Topics:** Damage and Destruction, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.damageAssisted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.TotalEfficiencyDetailsHeader"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.damageAssistedStun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.TotalEfficiencyDetailsHeader"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.damageAssistedStunTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.TotalEfficiencyDetailsHeader"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.damageAssistedTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.TotalEfficiencyDetailsHeader"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.damageBlockedByArmor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.TotalEfficiencyDetailsHeader"
}

**Additional Topics:** Armor and Protection, Battle Logic, Damage and Destruction, Entities and Components

### gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.damageBlockedTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.TotalEfficiencyDetailsHeader"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.damageDealt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.TotalEfficiencyDetailsHeader"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.damageDealtTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.TotalEfficiencyDetailsHeader"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.hasEfficencyStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.TotalEfficiencyDetailsHeader"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.kills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.TotalEfficiencyDetailsHeader"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.killsTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.TotalEfficiencyDetailsHeader"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TotalEfficiencyDetailsHeader"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.spotted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.TotalEfficiencyDetailsHeader"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.spottedTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.personal.TotalEfficiencyDetailsHeader"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.TotalPersonalAchievementsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "addComponent", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.shared.BiDiStatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.personal.TotalPersonalAchievementsBlock.addComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TotalPersonalAchievementsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.personal.TotalPersonalAchievementsBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal.TotalPersonalAchievementsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.personal._DetailsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_isEmpty", 
    "isEmpty"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal._DetailsBlock.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.personal._DetailsBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal._UNDEFINED_EFFICIENCY_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal._logger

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Logging and Diagnostics

### gui.battle_results.components.personal.ceil

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

ceil(x)

Return the ceiling of x as a float.
This is the smallest integral value >= x.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.fillKillerInfoBlock

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleStateBlock, deathReason, killerID, reusable, result)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.personal.getIconShopPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, File System and Packages

### gui.battle_results.components.personal.getSmallIconPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, File System and Packages

### gui.battle_results.components.personal.getTypeBigIconPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, File System and Packages

### gui.battle_results.components.personal.isWotPlusBonusEnabledInConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.personal.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

## Relationships

- gui.battle_results.components.personal.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.level (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.battle_results.components.personal.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.battle_results.components.personal.DetailsPlayerNameBlock - **INHERITS** -> gui.battle_results.components.shared.PlayerNameBlock (Runtime class __bases__)
- gui.battle_results.components.personal.DetailsPlayerNameBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.DetailsPlayerNameBlock.regionLabel (Runtime property descriptor)
- gui.battle_results.components.personal.DetailsPlayerNameBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.DetailsPlayerNameBlock.realNameLabel (Runtime property descriptor)
- gui.battle_results.components.personal.DetailsPlayerNameBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.DetailsPlayerNameBlock.fakeNameLabel (Runtime property descriptor)
- gui.battle_results.components.personal.DetailsPlayerNameBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.DetailsPlayerNameBlock.clanLabel (Runtime property descriptor)
- gui.battle_results.components.personal.DetailsPlayerNameBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.DetailsPlayerNameBlock.fullNameLabel (Runtime property descriptor)
- gui.battle_results.components.personal._DetailsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.personal._DetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal._DetailsBlock.isEmpty (Runtime class dictionary)
- gui.battle_results.components.personal.ArmorUsingDetailsBlock - **INHERITS** -> gui.battle_results.components.personal._DetailsBlock (Runtime class __bases__)
- gui.battle_results.components.personal.ArmorUsingDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.ArmorUsingDetailsBlock.armorValues (Runtime property descriptor)
- gui.battle_results.components.personal.ArmorUsingDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.ArmorUsingDetailsBlock.usedArmorCount (Runtime property descriptor)
- gui.battle_results.components.personal.ArmorUsingDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.ArmorUsingDetailsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.personal.ArmorUsingDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.ArmorUsingDetailsBlock.armorNames (Runtime property descriptor)
- gui.battle_results.components.personal.PlayerRank - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.personal.PlayerRank - **DECLARES_METHOD** -> gui.battle_results.components.personal.PlayerRank._convert (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getResource (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.battle_results.components.personal.RES_ICONS - **DECLARES_METHOD** -> gui.battle_results.components.personal.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.battle_results.components.personal.StunDetailsBlock - **INHERITS** -> gui.battle_results.components.personal._DetailsBlock (Runtime class __bases__)
- gui.battle_results.components.personal.StunDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.StunDetailsBlock.stunValues (Runtime property descriptor)
- gui.battle_results.components.personal.StunDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.StunDetailsBlock.stunNames (Runtime property descriptor)
- gui.battle_results.components.personal.StunDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.StunDetailsBlock.stunDuration (Runtime property descriptor)
- gui.battle_results.components.personal.StunDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.StunDetailsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.personal.StunDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.StunDetailsBlock.stunNum (Runtime property descriptor)
- gui.battle_results.components.personal.StunDataFlag - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.personal.StunDataFlag - **DECLARES_METHOD** -> gui.battle_results.components.personal.StunDataFlag._convert (Runtime class dictionary)
- gui.battle_results.components.personal.BATTLE_RESULTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.personal.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.personal.BATTLE_RESULTS.getDetailsCalculation (Runtime class dictionary)
- gui.battle_results.components.personal.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.personal.BATTLE_RESULTS.getTeamStatsInfotipBody (Runtime class dictionary)
- gui.battle_results.components.personal.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.personal.BATTLE_RESULTS.getDetailsTimeLbl (Runtime class dictionary)
- gui.battle_results.components.personal.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.personal.BATTLE_RESULTS.getTeamStatsInfotipHeader (Runtime class dictionary)
- gui.battle_results.components.personal.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.personal.BATTLE_RESULTS.getTeamStatsLabel (Runtime class dictionary)
- gui.battle_results.components.personal.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.personal.BATTLE_RESULTS.getVehicleDeadState (Runtime class dictionary)
- gui.battle_results.components.personal - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.battle_results.components.personal.KillerPlayerNameBlock - **INHERITS** -> gui.battle_results.components.shared.PlayerNameBlock (Runtime class __bases__)
- gui.battle_results.components.personal.KillerPlayerNameBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.KillerPlayerNameBlock._KillerPlayerNameBlock__setKillerInfo (Runtime class dictionary)
- gui.battle_results.components.personal.KillerPlayerNameBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.KillerPlayerNameBlock.realNameLabel (Runtime property descriptor)
- gui.battle_results.components.personal.KillerPlayerNameBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.KillerPlayerNameBlock.regionLabel (Runtime property descriptor)
- gui.battle_results.components.personal.KillerPlayerNameBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.KillerPlayerNameBlock._KillerPlayerNameBlock__getFakeNameLabel (Runtime class dictionary)
- gui.battle_results.components.personal.KillerPlayerNameBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.KillerPlayerNameBlock.fakeNameLabel (Runtime property descriptor)
- gui.battle_results.components.personal.KillerPlayerNameBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.KillerPlayerNameBlock.clanLabel (Runtime property descriptor)
- gui.battle_results.components.personal.KillerPlayerNameBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.KillerPlayerNameBlock.fullNameLabel (Runtime property descriptor)
- gui.battle_results.components.personal.KillerPlayerNameBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.KillerPlayerNameBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.personal - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.battle_results.components.personal.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.battle_results.components.personal.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.battle_results.components.personal.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.battle_results.components.personal.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.battle_results.components.personal.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_results.components.personal.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.battle_results.components.personal.PersonalPlayerNameBlock - **INHERITS** -> gui.battle_results.components.shared.PlayerNameBlock (Runtime class __bases__)
- gui.battle_results.components.personal.PersonalPlayerNameBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PersonalPlayerNameBlock.regionLabel (Runtime property descriptor)
- gui.battle_results.components.personal.PersonalPlayerNameBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PersonalPlayerNameBlock.realNameLabel (Runtime property descriptor)
- gui.battle_results.components.personal.PersonalPlayerNameBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PersonalPlayerNameBlock.fakeNameLabel (Runtime property descriptor)
- gui.battle_results.components.personal.PersonalPlayerNameBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PersonalPlayerNameBlock.clanLabel (Runtime property descriptor)
- gui.battle_results.components.personal.PersonalPlayerNameBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PersonalPlayerNameBlock.fullNameLabel (Runtime property descriptor)
- gui.battle_results.components.personal.PersonalPlayerNameBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.PersonalPlayerNameBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.personal.TeamBaseDetailsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.personal.TeamBaseDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.TeamBaseDetailsBlock.captureTotalItems (Runtime property descriptor)
- gui.battle_results.components.personal.TeamBaseDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.TeamBaseDetailsBlock.captureNames (Runtime property descriptor)
- gui.battle_results.components.personal.TeamBaseDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.TeamBaseDetailsBlock.defenceValues (Runtime property descriptor)
- gui.battle_results.components.personal.TeamBaseDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.TeamBaseDetailsBlock.label (Runtime property descriptor)
- gui.battle_results.components.personal.TeamBaseDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.TeamBaseDetailsBlock.defenceTotalItems (Runtime property descriptor)
- gui.battle_results.components.personal.TeamBaseDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.TeamBaseDetailsBlock.isEnemyBase (Runtime property descriptor)
- gui.battle_results.components.personal.TeamBaseDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.TeamBaseDetailsBlock.captureValues (Runtime property descriptor)
- gui.battle_results.components.personal.TeamBaseDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.TeamBaseDetailsBlock.defenceNames (Runtime property descriptor)
- gui.battle_results.components.personal.TeamBaseDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.TeamBaseDetailsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.personal.TotalPersonalAchievementsBlock - **INHERITS** -> gui.battle_results.components.shared.BiDiStatsBlock (Runtime class __bases__)
- gui.battle_results.components.personal.TotalPersonalAchievementsBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.TotalPersonalAchievementsBlock.addComponent (Runtime class dictionary)
- gui.battle_results.components.personal.TotalPersonalAchievementsBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.TotalPersonalAchievementsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.personal.PremiumAccountFlag - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.personal.PremiumAccountFlag - **DECLARES_METHOD** -> gui.battle_results.components.personal.PremiumAccountFlag._convert (Runtime class dictionary)
- gui.battle_results.components.personal - **IMPORTS** -> gui.battle_results.components.style (Runtime module namespace reference)
- gui.battle_results.components.personal.AllyTeamBaseDetailBlock - **INHERITS** -> gui.battle_results.components.personal.TeamBaseDetailsBlock (Runtime class __bases__)
- gui.battle_results.components.personal.AllyTeamBaseDetailBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.AllyTeamBaseDetailBlock.captureTotalItems (Runtime property descriptor)
- gui.battle_results.components.personal.AllyTeamBaseDetailBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.AllyTeamBaseDetailBlock.captureNames (Runtime property descriptor)
- gui.battle_results.components.personal.AllyTeamBaseDetailBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.AllyTeamBaseDetailBlock.defenceValues (Runtime property descriptor)
- gui.battle_results.components.personal.AllyTeamBaseDetailBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.AllyTeamBaseDetailBlock.defenceTotalItems (Runtime property descriptor)
- gui.battle_results.components.personal.AllyTeamBaseDetailBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.AllyTeamBaseDetailBlock.isEnemyBase (Runtime property descriptor)
- gui.battle_results.components.personal.AllyTeamBaseDetailBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.AllyTeamBaseDetailBlock.captureValues (Runtime property descriptor)
- gui.battle_results.components.personal.AllyTeamBaseDetailBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.AllyTeamBaseDetailBlock.defenceNames (Runtime property descriptor)
- gui.battle_results.components.personal.AllyTeamBaseDetailBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.AllyTeamBaseDetailBlock.label (Runtime property descriptor)
- gui.battle_results.components.personal - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.battle_results.components.personal.IsTeamKillerFlag - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.personal.IsTeamKillerFlag - **DECLARES_METHOD** -> gui.battle_results.components.personal.IsTeamKillerFlag._convert (Runtime class dictionary)
- gui.battle_results.components.personal - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_results.components.personal.PremiumInfoBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.personal.PremiumInfoBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.PremiumInfoBlock.getVO (Runtime class dictionary)
- gui.battle_results.components.personal.PremiumInfoBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PremiumInfoBlock.visibleDetailsBtn (Runtime property descriptor)
- gui.battle_results.components.personal.PremiumInfoBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PremiumInfoBlock.premiumBonusStr (Runtime property descriptor)
- gui.battle_results.components.personal.PremiumInfoBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PremiumInfoBlock.inBattleQueue (Runtime property descriptor)
- gui.battle_results.components.personal.PremiumInfoBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.PremiumInfoBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.personal.PremiumInfoBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.PremiumInfoBlock._PremiumInfoBlock__setPremiumBonusData (Runtime class dictionary)
- gui.battle_results.components.personal.PremiumInfoBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PremiumInfoBlock.xpPremiumBonusStr (Runtime property descriptor)
- gui.battle_results.components.personal.PremiumInfoBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PremiumInfoBlock.creditsPremiumBonusStr (Runtime property descriptor)
- gui.battle_results.components.personal.PremiumInfoBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PremiumInfoBlock.isUpgradeToPremiumPlus (Runtime property descriptor)
- gui.battle_results.components.personal.PremiumInfoBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PremiumInfoBlock.backgroundIcon (Runtime property descriptor)
- gui.battle_results.components.personal.PremiumInfoBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PremiumInfoBlock.isGetPremium (Runtime property descriptor)
- gui.battle_results.components.personal.TotalEfficiencyDetailsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.personal.TotalEfficiencyDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.TotalEfficiencyDetailsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.personal - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.battle_results.components.personal.CritsDetailsBlock - **INHERITS** -> gui.battle_results.components.personal._DetailsBlock (Runtime class __bases__)
- gui.battle_results.components.personal.CritsDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.CritsDetailsBlock.criticalDevices (Runtime property descriptor)
- gui.battle_results.components.personal.CritsDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.CritsDetailsBlock.critsCount (Runtime property descriptor)
- gui.battle_results.components.personal.CritsDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.CritsDetailsBlock.destroyedDevices (Runtime property descriptor)
- gui.battle_results.components.personal.CritsDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.CritsDetailsBlock.destroyedTankmen (Runtime property descriptor)
- gui.battle_results.components.personal.CritsDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.CritsDetailsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.personal - **IMPORTS** -> gui.battle_results.components.shared (Runtime module namespace reference)
- gui.battle_results.components.personal - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_results.components.personal.PersonalVehicleNamesBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.personal.PersonalVehicleNamesBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.PersonalVehicleNamesBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.personal - **IMPORTS** -> random (Runtime module namespace reference)
- gui.battle_results.components.personal.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.personal.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.personal.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.components.personal.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.personal.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.battle_results.components.personal.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.personal.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.battle_results.components.personal.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.personal.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.battle_results.components.personal.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.personal.IBattleResultsService.fini (Runtime class dictionary)
- gui.battle_results.components.personal.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.personal.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.battle_results.components.personal.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.personal.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.battle_results.components.personal.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.personal.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.battle_results.components.personal.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.personal.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.battle_results.components.personal.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.personal.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.battle_results.components.personal.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.personal.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.battle_results.components.personal.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.personal.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.battle_results.components.personal.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.personal.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.battle_results.components.personal.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.personal.IBattleResultsService.clear (Runtime class dictionary)
- gui.battle_results.components.personal.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.personal.IBattleResultsService.postResult (Runtime class dictionary)
- gui.battle_results.components.personal.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.personal.IBattleResultsService.init (Runtime class dictionary)
- gui.battle_results.components.personal.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.personal.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.battle_results.components.personal.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.personal.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.battle_results.components.personal.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.personal.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.battle_results.components.personal.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.components.personal.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.components.personal.TotalEfficiencyDetailsHeader - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.personal.TotalEfficiencyDetailsHeader - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.killsTooltip (Runtime property descriptor)
- gui.battle_results.components.personal.TotalEfficiencyDetailsHeader - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.criticalDamages (Runtime property descriptor)
- gui.battle_results.components.personal.TotalEfficiencyDetailsHeader - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.damageAssistedTooltip (Runtime property descriptor)
- gui.battle_results.components.personal.TotalEfficiencyDetailsHeader - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.hasEfficencyStats (Runtime property descriptor)
- gui.battle_results.components.personal.TotalEfficiencyDetailsHeader - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.kills (Runtime property descriptor)
- gui.battle_results.components.personal.TotalEfficiencyDetailsHeader - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.damageBlockedTooltip (Runtime property descriptor)
- gui.battle_results.components.personal.TotalEfficiencyDetailsHeader - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.damageAssistedStun (Runtime property descriptor)
- gui.battle_results.components.personal.TotalEfficiencyDetailsHeader - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.spotted (Runtime property descriptor)
- gui.battle_results.components.personal.TotalEfficiencyDetailsHeader - **DECLARES_METHOD** -> gui.battle_results.components.personal.TotalEfficiencyDetailsHeader._TotalEfficiencyDetailsHeader__formatter (Runtime class dictionary)
- gui.battle_results.components.personal.TotalEfficiencyDetailsHeader - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.damageDealt (Runtime property descriptor)
- gui.battle_results.components.personal.TotalEfficiencyDetailsHeader - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.damageDealtTooltip (Runtime property descriptor)
- gui.battle_results.components.personal.TotalEfficiencyDetailsHeader - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.spottedTooltip (Runtime property descriptor)
- gui.battle_results.components.personal.TotalEfficiencyDetailsHeader - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.criticalDamagesTooltip (Runtime property descriptor)
- gui.battle_results.components.personal.TotalEfficiencyDetailsHeader - **DECLARES_METHOD** -> gui.battle_results.components.personal.TotalEfficiencyDetailsHeader._TotalEfficiencyDetailsHeader__makeEfficiencyHeaderTooltip (Runtime class dictionary)
- gui.battle_results.components.personal.TotalEfficiencyDetailsHeader - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.damageAssistedStunTooltip (Runtime property descriptor)
- gui.battle_results.components.personal.TotalEfficiencyDetailsHeader - **DECLARES_METHOD** -> gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.setRecord (Runtime class dictionary)
- gui.battle_results.components.personal.TotalEfficiencyDetailsHeader - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.damageBlockedByArmor (Runtime property descriptor)
- gui.battle_results.components.personal.TotalEfficiencyDetailsHeader - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.TotalEfficiencyDetailsHeader.damageAssisted (Runtime property descriptor)
- gui.battle_results.components.personal.CommendationsReceived - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.personal.CommendationsReceived - **DECLARES_METHOD** -> gui.battle_results.components.personal.CommendationsReceived._convert (Runtime class dictionary)
- gui.battle_results.components.personal.DynamicPremiumState - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.personal.DynamicPremiumState - **DECLARES_METHOD** -> gui.battle_results.components.personal.DynamicPremiumState.getVO (Runtime class dictionary)
- gui.battle_results.components.personal.DynamicPremiumState - **DECLARES_METHOD** -> gui.battle_results.components.personal.DynamicPremiumState._DynamicPremiumState__getIsApplied (Runtime class dictionary)
- gui.battle_results.components.personal.DynamicPremiumState - **DECLARES_METHOD** -> gui.battle_results.components.personal.DynamicPremiumState.setRecord (Runtime class dictionary)
- gui.battle_results.components.personal.PersonalAccountDBID - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.personal.PersonalAccountDBID - **DECLARES_METHOD** -> gui.battle_results.components.personal.PersonalAccountDBID._convert (Runtime class dictionary)
- gui.battle_results.components.personal.PlayerNoClanFlag - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.personal.PlayerNoClanFlag - **DECLARES_METHOD** -> gui.battle_results.components.personal.PlayerNoClanFlag._convert (Runtime class dictionary)
- gui.battle_results.components.personal.AssistDetailsBlock - **INHERITS** -> gui.battle_results.components.personal._DetailsBlock (Runtime class __bases__)
- gui.battle_results.components.personal.AssistDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.AssistDetailsBlock.damageAssistedValues (Runtime property descriptor)
- gui.battle_results.components.personal.AssistDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.AssistDetailsBlock.damageAssistedNames (Runtime property descriptor)
- gui.battle_results.components.personal.AssistDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.AssistDetailsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.personal.AssistDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.AssistDetailsBlock.damageAssisted (Runtime property descriptor)
- gui.battle_results.components.personal - **IMPORTS** -> gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.components.personal.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_results.components.personal.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_results.components.personal.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.IItemsCache.items (Runtime property descriptor)
- gui.battle_results.components.personal.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_results.components.personal.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.components.personal.IItemsCache.update (Runtime class dictionary)
- gui.battle_results.components.personal.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.components.personal.IItemsCache.fini (Runtime class dictionary)
- gui.battle_results.components.personal.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.components.personal.IItemsCache.init (Runtime class dictionary)
- gui.battle_results.components.personal.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.components.personal.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.update (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_results.components.personal.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.personal.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.components.personal - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.battle_results.components.personal.EpicVehicleNamesBlock - **INHERITS** -> gui.battle_results.components.personal.PersonalVehicleNamesBlock (Runtime class __bases__)
- gui.battle_results.components.personal.EpicVehicleNamesBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.EpicVehicleNamesBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.personal.PersonalVehiclesBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.personal.PersonalVehiclesBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.PersonalVehiclesBlock._createComponent (Runtime class dictionary)
- gui.battle_results.components.personal.PersonalVehiclesBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.PersonalVehiclesBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.personal.PersonalVehicleBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.personal.PersonalVehicleBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PersonalVehicleBlock.vehicleIcon (Runtime property descriptor)
- gui.battle_results.components.personal.PersonalVehicleBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PersonalVehicleBlock.vehicleStatePrefix (Runtime property descriptor)
- gui.battle_results.components.personal.PersonalVehicleBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PersonalVehicleBlock.vehicleStateSuffix (Runtime property descriptor)
- gui.battle_results.components.personal.PersonalVehicleBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PersonalVehicleBlock.killerID (Runtime property descriptor)
- gui.battle_results.components.personal.PersonalVehicleBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PersonalVehicleBlock.deathReason (Runtime property descriptor)
- gui.battle_results.components.personal.PersonalVehicleBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PersonalVehicleBlock.nationName (Runtime property descriptor)
- gui.battle_results.components.personal.PersonalVehicleBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PersonalVehicleBlock.vehicleState (Runtime property descriptor)
- gui.battle_results.components.personal.PersonalVehicleBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.PersonalVehicleBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.personal.PersonalVehicleBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PersonalVehicleBlock.isKilledByTeamKiller (Runtime property descriptor)
- gui.battle_results.components.personal.PersonalVehicleBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PersonalVehicleBlock.isVehicleStatusDefined (Runtime property descriptor)
- gui.battle_results.components.personal.PersonalVehicleBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PersonalVehicleBlock.isPrematureLeave (Runtime property descriptor)
- gui.battle_results.components.personal.PersonalVehicleBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.PersonalVehicleBlock.setVehicle (Runtime class dictionary)
- gui.battle_results.components.personal.PersonalVehicleBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.PersonalVehicleBlock.vehicleLevel (Runtime property descriptor)
- gui.battle_results.components.personal.PersonalVehicleBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.PersonalVehicleBlock._getVehicleIcon (Runtime class dictionary)
- gui.battle_results.components.personal.PersonalVehicleTypeIconsBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.personal.PersonalVehicleTypeIconsBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.PersonalVehicleTypeIconsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.personal - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_results.components.personal.EpicVehiclesBlock - **INHERITS** -> gui.battle_results.components.personal.PersonalVehiclesBlock (Runtime class __bases__)
- gui.battle_results.components.personal.EpicVehiclesBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.EpicVehiclesBlock._createComponent (Runtime class dictionary)
- gui.battle_results.components.personal.EpicVehiclesBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.EpicVehiclesBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.personal.DamageDetailsBlock - **INHERITS** -> gui.battle_results.components.personal._DetailsBlock (Runtime class __bases__)
- gui.battle_results.components.personal.DamageDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.DamageDetailsBlock.damageDealtValues (Runtime property descriptor)
- gui.battle_results.components.personal.DamageDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.DamageDetailsBlock.piercings (Runtime property descriptor)
- gui.battle_results.components.personal.DamageDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.DamageDetailsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.personal.DamageDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.DamageDetailsBlock.damageDealtNames (Runtime property descriptor)
- gui.battle_results.components.personal - **IMPORTS** -> gui.impl.lobby.premacc.premacc_helpers (Runtime module namespace reference)
- gui.battle_results.components.personal.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.battle_results.components.personal.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.battle_results.components.personal.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.battle_results.components.personal.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.battle_results.components.personal.PremiumPlusFlag - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.personal.PremiumPlusFlag - **DECLARES_METHOD** -> gui.battle_results.components.personal.PremiumPlusFlag._convert (Runtime class dictionary)
- gui.battle_results.components.personal - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_results.components.personal.EnemyTeamBaseDetailBlock - **INHERITS** -> gui.battle_results.components.personal.TeamBaseDetailsBlock (Runtime class __bases__)
- gui.battle_results.components.personal.EnemyTeamBaseDetailBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.EnemyTeamBaseDetailBlock.captureTotalItems (Runtime property descriptor)
- gui.battle_results.components.personal.EnemyTeamBaseDetailBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.EnemyTeamBaseDetailBlock.captureNames (Runtime property descriptor)
- gui.battle_results.components.personal.EnemyTeamBaseDetailBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.EnemyTeamBaseDetailBlock.defenceValues (Runtime property descriptor)
- gui.battle_results.components.personal.EnemyTeamBaseDetailBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.EnemyTeamBaseDetailBlock.defenceTotalItems (Runtime property descriptor)
- gui.battle_results.components.personal.EnemyTeamBaseDetailBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.EnemyTeamBaseDetailBlock.isEnemyBase (Runtime property descriptor)
- gui.battle_results.components.personal.EnemyTeamBaseDetailBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.EnemyTeamBaseDetailBlock.captureValues (Runtime property descriptor)
- gui.battle_results.components.personal.EnemyTeamBaseDetailBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.EnemyTeamBaseDetailBlock.defenceNames (Runtime property descriptor)
- gui.battle_results.components.personal.EnemyTeamBaseDetailBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.EnemyTeamBaseDetailBlock.label (Runtime property descriptor)
- gui.battle_results.components.personal.EpicVehicleBlock - **INHERITS** -> gui.battle_results.components.personal.PersonalVehicleBlock (Runtime class __bases__)
- gui.battle_results.components.personal.EpicVehicleBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.EpicVehicleBlock._getVehicleIcon (Runtime class dictionary)
- gui.battle_results.components.personal.STORE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.personal.CRIT_MASK_SUB_TYPES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_results.components.personal.EnemyDetailsBlock - **INHERITS** -> gui.battle_results.components.personal._DetailsBlock (Runtime class __bases__)
- gui.battle_results.components.personal.EnemyDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.EnemyDetailsBlock.spotted (Runtime property descriptor)
- gui.battle_results.components.personal.EnemyDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.EnemyDetailsBlock.vehicleIcon (Runtime property descriptor)
- gui.battle_results.components.personal.EnemyDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.EnemyDetailsBlock._setVehicle (Runtime class dictionary)
- gui.battle_results.components.personal.EnemyDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.EnemyDetailsBlock.deathReason (Runtime property descriptor)
- gui.battle_results.components.personal.EnemyDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.EnemyDetailsBlock.damageDealt (Runtime property descriptor)
- gui.battle_results.components.personal.EnemyDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.EnemyDetailsBlock.piercings (Runtime property descriptor)
- gui.battle_results.components.personal.EnemyDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.EnemyDetailsBlock._setPlayerInfo (Runtime class dictionary)
- gui.battle_results.components.personal.EnemyDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.EnemyDetailsBlock.vehicleName (Runtime property descriptor)
- gui.battle_results.components.personal.EnemyDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.EnemyDetailsBlock.setDeathReason (Runtime class dictionary)
- gui.battle_results.components.personal.EnemyDetailsBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.personal.EnemyDetailsBlock.killCount (Runtime property descriptor)
- gui.battle_results.components.personal.EnemyDetailsBlock - **DECLARES_METHOD** -> gui.battle_results.components.personal.EnemyDetailsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.personal.ATTACK_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.personal.ATTACK_REASON - **DECLARES_METHOD** -> gui.battle_results.components.personal.ATTACK_REASON.getIndex (Runtime class dictionary)
- gui.battle_results.components.personal.ATTACK_REASON - **DECLARES_METHOD** -> gui.battle_results.components.personal.ATTACK_REASON.getValue (Runtime class dictionary)
- gui.battle_results.components.personal - **IMPORTS** -> gui.shared.formatters.numbers (Runtime module namespace reference)