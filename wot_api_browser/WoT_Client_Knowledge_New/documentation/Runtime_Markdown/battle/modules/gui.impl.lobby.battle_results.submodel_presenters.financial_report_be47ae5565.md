# gui.impl.lobby.battle_results.submodel_presenters.financial_report

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.impl.lobby.battle_results.submodel_presenters.financial_report
- **Objects:** 235
- **Updated:** 2026-12-02 11:10:56

## Objects

### gui.impl.lobby.battle_results.submodel_presenters.financial_report

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_results/submodel_presenters/financial_report.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "AdditionalBonusModel", 
    "BattleResultsSubPresenter", 
    "BigWorld", 
    "BonusStates", 
    "CreditsStatisticsPacker", 
    "CrystalsDetailsPacker", 
    "CurrencyRecordsItemModel", 
    "FinancialReportModel", 
    "FinancialReportSubPresenter", 
    "FreeXpDetailsPacker", 
    "GoldStatisticsPacker", 
    "IGameSessionController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWotPlusController", 
    "ManageableBonusSubPresenter", 
    "PREMIUM_TYPE", 
    "PremiumConfigs", 
    "PremiumXpBonusRestriction", 
    "RS_TIER", 
    "WOT_PLUS_TIER_MAP", 
    "XpDetailsPacker", 
    "_RECORD", 
    "ceil", 
    "dependency", 
    "events", 
    "first", 
    "getAccountStatusToBRPS", 
    "getAdditionalXPFactor10FromResult", 
    "getAdditionalXpBonusDiff", 
    "getAdditionalXpBonusStatus", 
    "getBuyPremiumUrl", 
    "getLeftAdditionalBonus", 
    "getWotPlusShopUrl", 
    "isAddXpBonusStatusAcceptable", 
    "isAdditionalXpBonusAvailable", 
    "partial", 
    "premacc_helpers", 
    "server_settings", 
    "showDailyExpPageView", 
    "showShop", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_initialize", 
    "getBonusMultiplier", 
    "getCreditsThreshold", 
    "getDailyAppliedAdditionalXP", 
    "getDurationInDays", 
    "getHasAnyPremium", 
    "getHasBasicPremium", 
    "getHasPenalties", 
    "getHasPremium", 
    "getIsXpBonusEnabled", 
    "getLeftBonusCount", 
    "getLocalStorage", 
    "getRestriction", 
    "getState", 
    "getWasPremium", 
    "getWotPlusType", 
    "getXpDiff", 
    "onLocalStorageUpdated", 
    "onPremiumXpBonusApplied", 
    "onShowDetails", 
    "setBonusMultiplier", 
    "setCreditsThreshold", 
    "setDailyAppliedAdditionalXP", 
    "setDurationInDays", 
    "setHasAnyPremium", 
    "setHasBasicPremium", 
    "setHasPenalties", 
    "setHasPremium", 
    "setIsXpBonusEnabled", 
    "setLeftBonusCount", 
    "setLocalStorage", 
    "setRestriction", 
    "setState", 
    "setWasPremium", 
    "setWotPlusType", 
    "setXpDiff"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getBonusMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getCreditsThreshold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getDailyAppliedAdditionalXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getDurationInDays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getHasAnyPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getHasBasicPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getHasPenalties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getHasPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getIsXpBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getLeftBonusCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getLocalStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getWasPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getWotPlusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getXpDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setBonusMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setCreditsThreshold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setDailyAppliedAdditionalXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setDurationInDays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setHasAnyPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setHasBasicPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setHasPenalties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setHasPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setIsXpBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setLeftBonusCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setLocalStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setWasPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setWotPlusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setXpDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_battleResults", 
    "addSubPresenter", 
    "createContextMenu", 
    "createToolTipContent", 
    "finalize", 
    "getBattleResults", 
    "getViewModelType", 
    "initialize", 
    "packBattleResults", 
    "removeSubPacker"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.addSubPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.getBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.removeSubPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.BonusStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "PLUSEARNINGS", 
    "PLUSINFO", 
    "PLUSYOUROCK", 
    "PREMIUMADVERTISING", 
    "PREMIUMBONUS", 
    "PREMIUMEARNINGS", 
    "PREMIUMINFO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.BonusStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.BonusStates"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CreditsStatisticsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getEarnedConfig", 
    "_getExtractors"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
  ]
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CreditsStatisticsPacker._getEarnedConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CreditsStatisticsPacker"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CreditsStatisticsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CreditsStatisticsPacker"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 85, 
  "attribute_names": [
    "ACHIEVEMENT_CREDITS", 
    "ACHIEVEMENT_FREE_XP", 
    "ACHIEVEMENT_XP", 
    "ADDITIONAL_BONUS_FREE_XP", 
    "ADDITIONAL_BONUS_XP", 
    "AFK_VIOLATION", 
    "AOGAS_FACTOR", 
    "AUTO_EQUIP_CREDITS", 
    "AUTO_EQUIP_CRYSTALS", 
    "AUTO_LOAD_CREDITS", 
    "AUTO_REPAIR_CREDITS", 
    "BASE_EARNED_CREDITS", 
    "BATTLE_PAYMENTS_CREDITS", 
    "BOOSTERS_CREDITS", 
    "BOOSTERS_FREE_XP", 
    "BOOSTERS_XP", 
    "COMMON_CURRENCY", 
    "CREDITS", 
    "CRYSTAL", 
    "DESERTER_VIOLATION", 
    "EVENT_CRYSTALS", 
    "EVENT_FREE_XP", 
    "EVENT_PAYMENTS_CREDITS", 
    "EVENT_XP", 
    "FIRST_WIN_FREE_XP", 
    "FIRST_WIN_XP", 
    "FREE_XP", 
    "FREE_XP_PIGGY_BANK", 
    "FRIENDLY_FIRE_COMPENSATION_CREDITS", 
    "FRIENDLY_FIRE_PENALTY_CREDITS", 
    "FRIENDLY_FIRE_PENALTY_XP", 
    "GOLD", 
    "GOLD_EVENT_PAYMENTS", 
    "GOLD_PIGGY_BANK", 
    "HOLIDAY_OPS_CREDITS", 
    "HOLIDAY_OPS_FREE_XP", 
    "HOLIDAY_OPS_XP", 
    "IGR_BONUS_FREE_XP", 
    "IGR_BONUS_XP", 
    "INTERMEDIATE_TOTAL_CREDITS", 
    "INTERMEDIATE_TOTAL_GOLD", 
    "MILITARY_MANEUVERS_FREE_XP", 
    "ORIGINAL_CRYSTALS", 
    "ORIGINAL_FREE_XP", 
    "ORIGINAL_XP", 
    "PET_SYSTEM_BONUS_CREDITS", 
    "PET_SYSTEM_BONUS_XP", 
    "PIGGY_BANK_CREDITS", 
    "PREMIUM_VEHICLE_FREE_XP", 
    "PREMIUM_VEHICLE_XP", 
    "REFERRAL_BONUS_CREDITS", 
    "REFERRAL_BONUS_XP", 
    "SQUAD_BONUS_CREDITS", 
    "SQUAD_BONUS_XP", 
    "SQUAD_PENALTY_XP", 
    "SUICIDE_VIOLATION", 
    "TACTICAL_TRAINING_XP", 
    "TOTAL_CREDITS", 
    "TOTAL_CRYSTALS", 
    "TOTAL_FREE_XP", 
    "TOTAL_GOLD", 
    "TOTAL_XP", 
    "WOT_PLUS_BONUS_CREDITS", 
    "WOT_PLUS_BONUS_FREE_XP", 
    "WOT_PLUS_BONUS_XP", 
    "WOT_PLUS_PRO_BOOST_CREDITS", 
    "WOT_PLUS_PRO_BOOST_FREE_XP", 
    "WOT_PLUS_PRO_BOOST_XP", 
    "XP_COST", 
    "_initialize", 
    "getBaseValue", 
    "getCurrencyType", 
    "getDetailedItemRecords", 
    "getDetailedItemRecordsType", 
    "getParamName", 
    "getPremiumValue", 
    "setBaseValue", 
    "setCurrencyType", 
    "setDetailedItemRecords", 
    "setParamName", 
    "setPremiumValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getBaseValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getCurrencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecordsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getPremiumValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setBaseValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setCurrencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setDetailedItemRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setPremiumValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "credits", 
    "crystals", 
    "freeXp", 
    "getCreditsType", 
    "getCrystalsType", 
    "getFreeXpType", 
    "getGoldType", 
    "getXpType", 
    "gold", 
    "xp"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.crystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.freeXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.getCreditsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.getCrystalsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.getFreeXpType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.getGoldType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.getXpType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_FinancialReportSubPresenter__onXpBonusStatusChanged", 
    "_getCallbacks", 
    "_getListeners", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._FinancialReportSubPresenter__onXpBonusStatusChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FreeXpDetailsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getEarnedConfig", 
    "_getExtractors"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FreeXpDetailsPacker._getEarnedConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FreeXpDetailsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.FreeXpDetailsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FreeXpDetailsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
  ]
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_ManageableBonusSubPresenter__gameSession", 
    "_ManageableBonusSubPresenter__itemsCache", 
    "_ManageableBonusSubPresenter__lobbyContext", 
    "_ManageableBonusSubPresenter__onLocalStorageUpdated", 
    "_ManageableBonusSubPresenter__onPremiumStatusChanged", 
    "_ManageableBonusSubPresenter__onServerSettingsChanged", 
    "_ManageableBonusSubPresenter__onWotPlusChanged", 
    "_ManageableBonusSubPresenter__onXpBonusApplied", 
    "_ManageableBonusSubPresenter__onXpBonusStatusChanged", 
    "_ManageableBonusSubPresenter__wotPlusController", 
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_onShowDetails", 
    "arenaUniqueID", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onLocalStorageUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onPremiumStatusChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onWotPlusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusStatusChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._onShowDetails

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter.arenaUniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.PREMIUM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.PREMIUM_TYPE.activePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, premMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.PREMIUM_TYPE"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.PREMIUM_TYPE.initialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.PREMIUM_TYPE"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.PremiumConfigs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DAILY_BONUS", 
    "IS_PREFERRED_MAPS_ENABLED", 
    "PIGGY_BANK", 
    "PREFERRED_MAPS", 
    "PREM_QUESTS", 
    "PREM_SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.PremiumXpBonusRestriction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "DEPRECATEDRESULTS", 
    "FASTEREDUCATIONCREWACTIVE", 
    "FASTEREDUCATIONCREWNOTACTIVE", 
    "INVALIDBATTLETYPE", 
    "ISAPPLIED", 
    "ISNOTVICTORY", 
    "NOCREW", 
    "NORESTRICTION", 
    "NOTAPPLYINGERROR", 
    "NOVEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.PremiumXpBonusRestriction._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.PremiumXpBonusRestriction"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.RS_TIER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tier

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.XpDetailsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getEarnedConfig", 
    "_getExtractors"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.XpDetailsPacker._getEarnedConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.XpDetailsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.XpDetailsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.financial_report.XpDetailsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.financial_report._RECORD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_UNIQUE_ID", 
    "AVATARS", 
    "COMMON", 
    "COMMON_BOTS", 
    "PERSONAL", 
    "PERSONAL_AVATAR", 
    "PLAYERS", 
    "TOP_LEVEL_RECORDS", 
    "VEHICLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.ceil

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.getAccountStatusToBRPS

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.getAdditionalXPFactor10FromResult

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (result, reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.getAdditionalXpBonusDiff

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.getAdditionalXpBonusStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.getBuyPremiumUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.getLeftAdditionalBonus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.getWotPlusShopUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.isAddXpBonusStatusAcceptable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (status, _, __)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.isAdditionalXpBonusAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.showDailyExpPageView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (exitEvent=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.financial_report.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

## Relationships

- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.XpDetailsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.XpDetailsPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.XpDetailsPacker._getEarnedConfig (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.XpDetailsPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.XpDetailsPacker._getExtractors (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker._getExtractors (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.PremiumXpBonusRestriction - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.PremiumXpBonusRestriction - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.PremiumXpBonusRestriction._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker._getExtractors (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setBaseValue (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setDetailedItemRecords (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getParamName (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getCurrencyType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getPremiumValue (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setCurrencyType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setPremiumValue (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecords (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setParamName (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecordsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getBaseValue (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.BonusStates - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.BonusStates - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.BonusStates._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report - **IMPORTS** -> helpers.server_settings (Runtime module namespace reference)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IGameSessionController.isAdult (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report - **IMPORTS** -> gui.impl.lobby.premacc.premacc_helpers (Runtime module namespace reference)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.PremiumConfigs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getWotPlusType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setIsXpBonusEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getBonusMultiplier (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setXpDiff (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setHasBasicPremium (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getLeftBonusCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getXpDiff (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getState (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setHasPenalties (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getHasAnyPremium (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getHasPenalties (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setState (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setBonusMultiplier (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setWotPlusType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getHasBasicPremium (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setCreditsThreshold (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getWasPremium (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getIsXpBonusEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getCreditsThreshold (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setHasAnyPremium (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getDurationInDays (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setHasPremium (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setLocalStorage (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getRestriction (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getHasPremium (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setRestriction (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setDurationInDays (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getLocalStorage (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setDailyAppliedAdditionalXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setLeftBonusCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.getDailyAppliedAdditionalXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.AdditionalBonusModel.setWasPremium (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._FinancialReportSubPresenter__onXpBonusStatusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onLocalStorageUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onWotPlusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusApplied (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._onShowDetails (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter.arenaUniqueID (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusStatusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onPremiumStatusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.ManageableBonusSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.getFreeXpType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.freeXp (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.gold (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.getGoldType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.getXpType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.credits (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.crystals (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.getCreditsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.xp (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportModel.getCrystalsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FreeXpDetailsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FreeXpDetailsPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.FreeXpDetailsPacker._getEarnedConfig (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.FreeXpDetailsPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.FreeXpDetailsPacker._getExtractors (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CreditsStatisticsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CreditsStatisticsPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.CreditsStatisticsPacker._getEarnedConfig (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report.CreditsStatisticsPacker - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.CreditsStatisticsPacker._getExtractors (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report._RECORD - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.financial_report - **IMPORTS** -> BigWorld (Runtime module namespace reference)