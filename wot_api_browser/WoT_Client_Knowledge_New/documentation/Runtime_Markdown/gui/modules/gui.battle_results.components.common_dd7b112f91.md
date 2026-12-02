# gui.battle_results.components.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.battle_results.components.common
- **Objects:** 127
- **Updated:** 2026-12-02 11:04:26

## Objects

### gui.battle_results.components.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/components/common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "ARENA_GUI_TYPE", 
    "AllyTeamClanTitle", 
    "ArenaDateTimeItem", 
    "ArenaDurationItem", 
    "ArenaDurationVO", 
    "ArenaIconItem", 
    "ArenaNameItem", 
    "ArenaShortTimeVO", 
    "BasesCapturedVO", 
    "ClanInfoBlock", 
    "ClansInfoBlock", 
    "EligibleForCrystalRewards", 
    "EnemyTeamClanTitle", 
    "EpicBattleBattleFinishResultBlock", 
    "FINISH_REASON", 
    "FinishResultMeta", 
    "IBattleSessionProvider", 
    "ONE_MINUTE", 
    "ObjectivesDestroyedVO", 
    "ObjectivesReachedVO", 
    "PlayerKillingTimeVO", 
    "R", 
    "RegularArenaFullNameItem", 
    "RegularFinishResultBlock", 
    "ShowRateSatisfactionCmp", 
    "SortieTeamsUiVisibility", 
    "StrongholdBattleFinishResultBlock", 
    "TeamsUiVisibility", 
    "UI_VISIBILITY", 
    "WinStatus", 
    "_ARENA_FULL_NAME_FORMAT", 
    "_ARENA_TYPE_EXT_FORMAT", 
    "_ARENA_TYPE_FORMAT", 
    "_TEAM_RESULT", 
    "backport", 
    "base", 
    "dependency", 
    "getArenaNameStr", 
    "getRegularFinishResultResource", 
    "i18n", 
    "makeArenaFullName", 
    "makeEpicBattleFinishResultLabel", 
    "makeRegularFinishResultLabel", 
    "playerSatisfactionSchema", 
    "style", 
    "toUpper"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS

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

### gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ARENA_GUI_TYPE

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

### gui.battle_results.components.common.AllyTeamClanTitle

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

### gui.battle_results.components.common.AllyTeamClanTitle._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.AllyTeamClanTitle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ArenaDateTimeItem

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

### gui.battle_results.components.common.ArenaDateTimeItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.ArenaDateTimeItem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ArenaDurationItem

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

### gui.battle_results.components.common.ArenaDurationItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.ArenaDurationItem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ArenaDurationVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.common.ArenaDurationItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ArenaDurationVO._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.ArenaDurationVO"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ArenaIconItem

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

### gui.battle_results.components.common.ArenaIconItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.ArenaIconItem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ArenaNameItem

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

### gui.battle_results.components.common.ArenaNameItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.ArenaNameItem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ArenaShortTimeVO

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

### gui.battle_results.components.common.ArenaShortTimeVO._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.ArenaShortTimeVO"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.BasesCapturedVO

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

### gui.battle_results.components.common.BasesCapturedVO._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.BasesCapturedVO"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ClanInfoBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clanAbbrev", 
    "clanDBID", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ClanInfoBlock.clanAbbrev

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.ClanInfoBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ClanInfoBlock.clanDBID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.ClanInfoBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ClanInfoBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.ClanInfoBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ClansInfoBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "allies", 
    "enemies", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ClansInfoBlock.allies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.ClansInfoBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ClansInfoBlock.enemies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.ClansInfoBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ClansInfoBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.ClansInfoBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.EligibleForCrystalRewards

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.common.EligibleForCrystalRewards._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.EligibleForCrystalRewards"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.common.EnemyTeamClanTitle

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

### gui.battle_results.components.common.EnemyTeamClanTitle._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.EnemyTeamClanTitle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.EpicBattleBattleFinishResultBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "finishReasonClarificationLabel", 
    "finishReasonLabel", 
    "fullResultLabel", 
    "sessionProvider", 
    "setRecord", 
    "shortResultLabel"
  ], 
  "bases": [
    "gui.battle_results.components.common.RegularFinishResultBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.EpicBattleBattleFinishResultBlock.finishReasonClarificationLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.EpicBattleBattleFinishResultBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.EpicBattleBattleFinishResultBlock.finishReasonLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.EpicBattleBattleFinishResultBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.EpicBattleBattleFinishResultBlock.fullResultLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.EpicBattleBattleFinishResultBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.EpicBattleBattleFinishResultBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.EpicBattleBattleFinishResultBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.EpicBattleBattleFinishResultBlock.shortResultLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.EpicBattleBattleFinishResultBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.FINISH_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AFK", 
    "ALLY_KILLED", 
    "BASE", 
    "DAMAGE_DEALT", 
    "DESTROYED_OBJECTS", 
    "DRAW_RESOLVED_REASONS", 
    "EXTERMINATION", 
    "FAILURE", 
    "FIRST_KILL", 
    "OBJECTIVES_COMPLETED", 
    "OWN_VEHICLE_DESTROYED", 
    "RIGGED_BATTLE", 
    "SURVIVORS_LEFT", 
    "TECHNICAL", 
    "TIMEOUT", 
    "UNKNOWN", 
    "WIN_POINTS", 
    "WIN_POINTS_CAP"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.FinishResultMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.base.DictMeta"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

### gui.battle_results.components.common.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.battle_results.components.common.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Controls and Input

### gui.battle_results.components.common.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### gui.battle_results.components.common.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### gui.battle_results.components.common.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

### gui.battle_results.components.common.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

### gui.battle_results.components.common.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

### gui.battle_results.components.common.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.common.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.common.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.common.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.common.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.common.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.common.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ONE_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ObjectivesDestroyedVO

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

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ObjectivesDestroyedVO._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.ObjectivesDestroyedVO"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ObjectivesReachedVO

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.common.ObjectivesReachedVO._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.ObjectivesReachedVO"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.common.PlayerKillingTimeVO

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

### gui.battle_results.components.common.PlayerKillingTimeVO._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.PlayerKillingTimeVO"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.RegularArenaFullNameItem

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

### gui.battle_results.components.common.RegularArenaFullNameItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.RegularArenaFullNameItem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.RegularFinishResultBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "finishReasonClarificationLabel", 
    "finishReasonLabel", 
    "fullResultLabel", 
    "setRecord", 
    "shortResultLabel"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.RegularFinishResultBlock.finishReasonClarificationLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.RegularFinishResultBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.RegularFinishResultBlock.finishReasonLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.RegularFinishResultBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.RegularFinishResultBlock.fullResultLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.RegularFinishResultBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.RegularFinishResultBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.RegularFinishResultBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.RegularFinishResultBlock.shortResultLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.RegularFinishResultBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.ShowRateSatisfactionCmp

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

### gui.battle_results.components.common.ShowRateSatisfactionCmp._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.ShowRateSatisfactionCmp"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.SortieTeamsUiVisibility

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.common.TeamsUiVisibility"
  ]
}

**Additional Topics:** Battle Logic, Detection and Visibility, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.SortieTeamsUiVisibility._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.SortieTeamsUiVisibility"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.StrongholdBattleFinishResultBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "finishReasonClarificationLabel", 
    "finishReasonLabel", 
    "fullResultLabel", 
    "sessionProvider", 
    "setRecord", 
    "shortResultLabel"
  ], 
  "bases": [
    "gui.battle_results.components.common.RegularFinishResultBlock"
  ]
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.StrongholdBattleFinishResultBlock.finishReasonClarificationLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.StrongholdBattleFinishResultBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.StrongholdBattleFinishResultBlock.finishReasonLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.StrongholdBattleFinishResultBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.StrongholdBattleFinishResultBlock.fullResultLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.StrongholdBattleFinishResultBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.StrongholdBattleFinishResultBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.StrongholdBattleFinishResultBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.StrongholdBattleFinishResultBlock.shortResultLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.common.StrongholdBattleFinishResultBlock"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.TeamsUiVisibility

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

**Additional Topics:** Battle Logic, Detection and Visibility, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.TeamsUiVisibility._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.TeamsUiVisibility"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.UI_VISIBILITY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "SHOW_RESOURCES", 
    "SHOW_SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Detection and Visibility, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.WinStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DRAW", 
    "LOSE", 
    "WIN", 
    "empty", 
    "fromWinnerTeam", 
    "getStatus", 
    "isDraw", 
    "isLose", 
    "isValid", 
    "isWin"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.WinStatus.empty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.WinStatus"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.WinStatus.fromWinnerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, winnerTeam, isAlly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.WinStatus"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.WinStatus.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.WinStatus"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.WinStatus.isDraw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.WinStatus"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.WinStatus.isLose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.WinStatus"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.WinStatus.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.WinStatus"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.WinStatus.isWin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.common.WinStatus"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common._ARENA_FULL_NAME_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

#battle_results:common/arena/fullName

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common._ARENA_TYPE_EXT_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

#menu:loading/battleTypes/{0}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common._ARENA_TYPE_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

#arenas:type/{0}/name

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common._TEAM_RESULT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFEAT", 
    "DRAW", 
    "ENDED", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.getArenaNameStr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.getRegularFinishResultResource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (finishReason, teamResult)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.common.makeArenaFullName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaTypeName, i18nKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.makeEpicBattleFinishResultLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (finishReason, teamResult)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.makeRegularFinishResultLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (finishReason, teamResult)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.common.toUpper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (string)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

## Relationships

- gui.battle_results.components.common.EnemyTeamClanTitle - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.EnemyTeamClanTitle - **DECLARES_METHOD** -> gui.battle_results.components.common.EnemyTeamClanTitle._convert (Runtime class dictionary)
- gui.battle_results.components.common.ArenaDurationVO - **INHERITS** -> gui.battle_results.components.common.ArenaDurationItem (Runtime class __bases__)
- gui.battle_results.components.common.ArenaDurationVO - **DECLARES_METHOD** -> gui.battle_results.components.common.ArenaDurationVO._convert (Runtime class dictionary)
- gui.battle_results.components.common.ShowRateSatisfactionCmp - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.ShowRateSatisfactionCmp - **DECLARES_METHOD** -> gui.battle_results.components.common.ShowRateSatisfactionCmp._convert (Runtime class dictionary)
- gui.battle_results.components.common - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.battle_results.components.common - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.battle_results.components.common.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.battle_results.components.common.WinStatus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.common.WinStatus - **DECLARES_METHOD** -> gui.battle_results.components.common.WinStatus.isWin (Runtime class dictionary)
- gui.battle_results.components.common.WinStatus - **DECLARES_METHOD** -> gui.battle_results.components.common.WinStatus.isDraw (Runtime class dictionary)
- gui.battle_results.components.common.WinStatus - **DECLARES_METHOD** -> gui.battle_results.components.common.WinStatus.isValid (Runtime class dictionary)
- gui.battle_results.components.common.WinStatus - **DECLARES_METHOD** -> gui.battle_results.components.common.WinStatus.getStatus (Runtime class dictionary)
- gui.battle_results.components.common.WinStatus - **DECLARES_METHOD** -> gui.battle_results.components.common.WinStatus.fromWinnerTeam (Runtime class dictionary)
- gui.battle_results.components.common.WinStatus - **DECLARES_METHOD** -> gui.battle_results.components.common.WinStatus.isLose (Runtime class dictionary)
- gui.battle_results.components.common.WinStatus - **DECLARES_METHOD** -> gui.battle_results.components.common.WinStatus.empty (Runtime class dictionary)
- gui.battle_results.components.common.TeamsUiVisibility - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.TeamsUiVisibility - **DECLARES_METHOD** -> gui.battle_results.components.common.TeamsUiVisibility._convert (Runtime class dictionary)
- gui.battle_results.components.common - **IMPORTS** -> gui.battle_results.components.style (Runtime module namespace reference)
- gui.battle_results.components.common.UI_VISIBILITY - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.common.BasesCapturedVO - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.BasesCapturedVO - **DECLARES_METHOD** -> gui.battle_results.components.common.BasesCapturedVO._convert (Runtime class dictionary)
- gui.battle_results.components.common.ArenaDateTimeItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.ArenaDateTimeItem - **DECLARES_METHOD** -> gui.battle_results.components.common.ArenaDateTimeItem._convert (Runtime class dictionary)
- gui.battle_results.components.common.AllyTeamClanTitle - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.AllyTeamClanTitle - **DECLARES_METHOD** -> gui.battle_results.components.common.AllyTeamClanTitle._convert (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_results.components.common.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_results.components.common.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_results.components.common.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_results.components.common.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_results.components.common.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_results.components.common.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_results.components.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_results.components.common.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_results.components.common.RegularFinishResultBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.common.RegularFinishResultBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.common.RegularFinishResultBlock.finishReasonLabel (Runtime property descriptor)
- gui.battle_results.components.common.RegularFinishResultBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.common.RegularFinishResultBlock.shortResultLabel (Runtime property descriptor)
- gui.battle_results.components.common.RegularFinishResultBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.common.RegularFinishResultBlock.fullResultLabel (Runtime property descriptor)
- gui.battle_results.components.common.RegularFinishResultBlock - **DECLARES_METHOD** -> gui.battle_results.components.common.RegularFinishResultBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.common.RegularFinishResultBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.common.RegularFinishResultBlock.finishReasonClarificationLabel (Runtime property descriptor)
- gui.battle_results.components.common.ClansInfoBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.common.ClansInfoBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.common.ClansInfoBlock.allies (Runtime property descriptor)
- gui.battle_results.components.common.ClansInfoBlock - **DECLARES_METHOD** -> gui.battle_results.components.common.ClansInfoBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.common.ClansInfoBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.common.ClansInfoBlock.enemies (Runtime property descriptor)
- gui.battle_results.components.common.StrongholdBattleFinishResultBlock - **INHERITS** -> gui.battle_results.components.common.RegularFinishResultBlock (Runtime class __bases__)
- gui.battle_results.components.common.StrongholdBattleFinishResultBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.common.StrongholdBattleFinishResultBlock.finishReasonLabel (Runtime property descriptor)
- gui.battle_results.components.common.StrongholdBattleFinishResultBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.common.StrongholdBattleFinishResultBlock.fullResultLabel (Runtime property descriptor)
- gui.battle_results.components.common.StrongholdBattleFinishResultBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.common.StrongholdBattleFinishResultBlock.shortResultLabel (Runtime property descriptor)
- gui.battle_results.components.common.StrongholdBattleFinishResultBlock - **DECLARES_METHOD** -> gui.battle_results.components.common.StrongholdBattleFinishResultBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.common.StrongholdBattleFinishResultBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.common.StrongholdBattleFinishResultBlock.finishReasonClarificationLabel (Runtime property descriptor)
- gui.battle_results.components.common.EpicBattleBattleFinishResultBlock - **INHERITS** -> gui.battle_results.components.common.RegularFinishResultBlock (Runtime class __bases__)
- gui.battle_results.components.common.EpicBattleBattleFinishResultBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.common.EpicBattleBattleFinishResultBlock.finishReasonLabel (Runtime property descriptor)
- gui.battle_results.components.common.EpicBattleBattleFinishResultBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.common.EpicBattleBattleFinishResultBlock.fullResultLabel (Runtime property descriptor)
- gui.battle_results.components.common.EpicBattleBattleFinishResultBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.common.EpicBattleBattleFinishResultBlock.shortResultLabel (Runtime property descriptor)
- gui.battle_results.components.common.EpicBattleBattleFinishResultBlock - **DECLARES_METHOD** -> gui.battle_results.components.common.EpicBattleBattleFinishResultBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.common.EpicBattleBattleFinishResultBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.common.EpicBattleBattleFinishResultBlock.finishReasonClarificationLabel (Runtime property descriptor)
- gui.battle_results.components.common.FinishResultMeta - **INHERITS** -> gui.battle_results.components.base.DictMeta (Runtime class __bases__)
- gui.battle_results.components.common.EligibleForCrystalRewards - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.EligibleForCrystalRewards - **DECLARES_METHOD** -> gui.battle_results.components.common.EligibleForCrystalRewards._convert (Runtime class dictionary)
- gui.battle_results.components.common.RegularArenaFullNameItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.RegularArenaFullNameItem - **DECLARES_METHOD** -> gui.battle_results.components.common.RegularArenaFullNameItem._convert (Runtime class dictionary)
- gui.battle_results.components.common.SortieTeamsUiVisibility - **INHERITS** -> gui.battle_results.components.common.TeamsUiVisibility (Runtime class __bases__)
- gui.battle_results.components.common.SortieTeamsUiVisibility - **DECLARES_METHOD** -> gui.battle_results.components.common.SortieTeamsUiVisibility._convert (Runtime class dictionary)
- gui.battle_results.components.common.ObjectivesReachedVO - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.ObjectivesReachedVO - **DECLARES_METHOD** -> gui.battle_results.components.common.ObjectivesReachedVO._convert (Runtime class dictionary)
- gui.battle_results.components.common.ArenaNameItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.ArenaNameItem - **DECLARES_METHOD** -> gui.battle_results.components.common.ArenaNameItem._convert (Runtime class dictionary)
- gui.battle_results.components.common.PlayerKillingTimeVO - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.PlayerKillingTimeVO - **DECLARES_METHOD** -> gui.battle_results.components.common.PlayerKillingTimeVO._convert (Runtime class dictionary)
- gui.battle_results.components.common.ObjectivesDestroyedVO - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.ObjectivesDestroyedVO - **DECLARES_METHOD** -> gui.battle_results.components.common.ObjectivesDestroyedVO._convert (Runtime class dictionary)
- gui.battle_results.components.common.ArenaShortTimeVO - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.ArenaShortTimeVO - **DECLARES_METHOD** -> gui.battle_results.components.common.ArenaShortTimeVO._convert (Runtime class dictionary)
- gui.battle_results.components.common - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_results.components.common.ArenaIconItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.ArenaIconItem - **DECLARES_METHOD** -> gui.battle_results.components.common.ArenaIconItem._convert (Runtime class dictionary)
- gui.battle_results.components.common - **IMPORTS** -> gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.components.common.ArenaDurationItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.common.ArenaDurationItem - **DECLARES_METHOD** -> gui.battle_results.components.common.ArenaDurationItem._convert (Runtime class dictionary)
- gui.battle_results.components.common.ClanInfoBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.common.ClanInfoBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.common.ClanInfoBlock.clanDBID (Runtime property descriptor)
- gui.battle_results.components.common.ClanInfoBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.common.ClanInfoBlock.clanAbbrev (Runtime property descriptor)
- gui.battle_results.components.common.ClanInfoBlock - **DECLARES_METHOD** -> gui.battle_results.components.common.ClanInfoBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.common._TEAM_RESULT - **INHERITS** -> __builtin__.object (Runtime class __bases__)