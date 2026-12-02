# frontline.gui.financial_report_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline.gui.financial_report_packers
- **Objects:** 78
- **Updated:** 2026-12-02 10:59:08

## Objects

### frontline.gui.financial_report_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/financial_report_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "AUTO_EQUIP_CRYSTALS", 
    "CurrenciesConstants", 
    "CurrencyRecord", 
    "DetailedCurrencyPacker", 
    "EVENT_CRYSTALS", 
    "FinancialRecordValues", 
    "FrontlineCreditsStatisticsPacker", 
    "FrontlineCrystalsDetailsPacker", 
    "FrontlineDetailedCurrencyPacker", 
    "FrontlineFreeXpDetailsPacker", 
    "FrontlineGoldStatisticsPacker", 
    "FrontlineXpDetailsPacker", 
    "ORIGINAL_CRYSTALS", 
    "R", 
    "RANK_BONUS_XP", 
    "RecordsIterator", 
    "SoftException", 
    "TOTAL_CRYSTALS", 
    "absolute_import", 
    "common_records", 
    "credits_records", 
    "first", 
    "free_xp_records", 
    "getBaseAccountValue", 
    "getDirectFreeXpRecords", 
    "getDirectMoneyRecords", 
    "getDirectXpRecords", 
    "getPremiumAccountValue", 
    "gold_records", 
    "lzip", 
    "xp_records", 
    "zip_longest"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS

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

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.financial_report_packers.AUTO_EQUIP_CRYSTALS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "recordNames", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "subtractRecords", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "baseAccountValueExtractor", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "premiumAccountValueExtractor", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "detailsValuesExtractors", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "capsToBeChecked", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "paramName", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "label", 
      "type": "_wulf.ResAccessor"
    }, 
    {
      "name": "modifiers", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "showZeroValue", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "currencyType", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.CurrenciesConstants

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

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.CurrencyRecord

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CurrencyRecord(recordNames, subtractRecords, baseAccountValueExtractor, premiumAccountValueExtractor, detailsValuesExtractors, capsToBeChecked, paramName, label, modifiers, showZeroValue, currencyType)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "baseAccountValueExtractor", 
    "capsToBeChecked", 
    "currencyType", 
    "detailsValuesExtractors", 
    "label", 
    "modifiers", 
    "paramName", 
    "premiumAccountValueExtractor", 
    "recordNames", 
    "showZeroValue", 
    "subtractRecords"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### frontline.gui.financial_report_packers.CurrencyRecord._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** User Interface, Progression and Economy

### frontline.gui.financial_report_packers.CurrencyRecord._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CurrencyRecord object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** User Interface, Progression and Economy

### frontline.gui.financial_report_packers.CurrencyRecord._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CurrencyRecord object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** User Interface, Progression and Economy

### frontline.gui.financial_report_packers.CurrencyRecord.baseAccountValueExtractor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** User Interface, Progression and Economy

### frontline.gui.financial_report_packers.CurrencyRecord.capsToBeChecked

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** User Interface, Progression and Economy

### frontline.gui.financial_report_packers.CurrencyRecord.currencyType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** User Interface, Progression and Economy

### frontline.gui.financial_report_packers.CurrencyRecord.detailsValuesExtractors

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** User Interface, Progression and Economy

### frontline.gui.financial_report_packers.CurrencyRecord.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** User Interface, Progression and Economy

### frontline.gui.financial_report_packers.CurrencyRecord.modifiers

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** User Interface, Progression and Economy

### frontline.gui.financial_report_packers.CurrencyRecord.paramName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** User Interface, Progression and Economy

### frontline.gui.financial_report_packers.CurrencyRecord.premiumAccountValueExtractor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### frontline.gui.financial_report_packers.CurrencyRecord.recordNames

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** User Interface, Progression and Economy

### frontline.gui.financial_report_packers.CurrencyRecord.showZeroValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** User Interface, Progression and Economy

### frontline.gui.financial_report_packers.CurrencyRecord.subtractRecords

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** User Interface, Progression and Economy

### frontline.gui.financial_report_packers.DetailedCurrencyPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_EXTRACTORS", 
    "_TOTAL", 
    "_createRecordModel", 
    "_fillRecords", 
    "_getEarnedConfig", 
    "_getExtractors", 
    "_getValues", 
    "_packAdditionalValues", 
    "_packGroup", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.ICurrencyPacker"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### frontline.gui.financial_report_packers.DetailedCurrencyPacker._createRecordModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults, record, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.DetailedCurrencyPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.financial_report_packers.DetailedCurrencyPacker._fillRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, recordsModel, battleResults, records, recordsConfigs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.DetailedCurrencyPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### frontline.gui.financial_report_packers.DetailedCurrencyPacker._getEarnedConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.DetailedCurrencyPacker"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration

### frontline.gui.financial_report_packers.DetailedCurrencyPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.DetailedCurrencyPacker"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### frontline.gui.financial_report_packers.DetailedCurrencyPacker._getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (battleResults, record, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.DetailedCurrencyPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### frontline.gui.financial_report_packers.DetailedCurrencyPacker._packAdditionalValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model, battleResults, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.DetailedCurrencyPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### frontline.gui.financial_report_packers.DetailedCurrencyPacker._packGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, records, battleResults, recordsConfigsExtractor, sourceConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.DetailedCurrencyPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### frontline.gui.financial_report_packers.DetailedCurrencyPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.DetailedCurrencyPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.financial_report_packers.EVENT_CRYSTALS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "recordNames", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "subtractRecords", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "baseAccountValueExtractor", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "premiumAccountValueExtractor", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "detailsValuesExtractors", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "capsToBeChecked", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "paramName", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "label", 
      "type": "_wulf.ResAccessor"
    }, 
    {
      "name": "modifiers", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "showZeroValue", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "currencyType", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

**Additional Topics:** Events and Handlers, User Interface

### frontline.gui.financial_report_packers.FinancialRecordValues

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

FinancialRecordValues(baseAccountValue, premiumAccountValue, additionalValue, extraValue, baseAccountValueWithWotPlus, premiumAccountValueWithWotPlus)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "additionalValue", 
    "baseAccountValue", 
    "baseAccountValueWithWotPlus", 
    "extraValue", 
    "premiumAccountValue", 
    "premiumAccountValueWithWotPlus"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### frontline.gui.financial_report_packers.FinancialRecordValues._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.FinancialRecordValues"
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.FinancialRecordValues._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new FinancialRecordValues object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.FinancialRecordValues"
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.FinancialRecordValues._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new FinancialRecordValues object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.FinancialRecordValues"
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.FinancialRecordValues.additionalValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.FinancialRecordValues"
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.FinancialRecordValues.baseAccountValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.FinancialRecordValues"
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.FinancialRecordValues.baseAccountValueWithWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.FinancialRecordValues"
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.FinancialRecordValues.extraValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.FinancialRecordValues"
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.FinancialRecordValues.premiumAccountValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.FinancialRecordValues"
}

**Additional Topics:** User Interface, Store and Purchases

### frontline.gui.financial_report_packers.FinancialRecordValues.premiumAccountValueWithWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.financial_report_packers.FinancialRecordValues"
}

**Additional Topics:** User Interface, Store and Purchases

### frontline.gui.financial_report_packers.FrontlineCreditsStatisticsPacker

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
    "frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker"
  ]
}

**Additional Topics:** Statistics and Analytics, User Interface, Progression and Economy

### frontline.gui.financial_report_packers.FrontlineCreditsStatisticsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.FrontlineCreditsStatisticsPacker"
}

**Additional Topics:** Statistics and Analytics, User Interface, Localization and Text, Progression and Economy

### frontline.gui.financial_report_packers.FrontlineCrystalsDetailsPacker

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
    "frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.FrontlineCrystalsDetailsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.FrontlineCrystalsDetailsPacker"
}

**Additional Topics:** User Interface, Localization and Text

### frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.financial_report_packers.FrontlineFreeXpDetailsPacker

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
    "frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.FrontlineFreeXpDetailsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.FrontlineFreeXpDetailsPacker"
}

**Additional Topics:** User Interface, Localization and Text

### frontline.gui.financial_report_packers.FrontlineGoldStatisticsPacker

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
    "frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker"
  ]
}

**Additional Topics:** Statistics and Analytics, User Interface

### frontline.gui.financial_report_packers.FrontlineGoldStatisticsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.FrontlineGoldStatisticsPacker"
}

**Additional Topics:** Statistics and Analytics, User Interface, Localization and Text

### frontline.gui.financial_report_packers.FrontlineXpDetailsPacker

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
    "frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.FrontlineXpDetailsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.FrontlineXpDetailsPacker"
}

**Additional Topics:** User Interface, Localization and Text

### frontline.gui.financial_report_packers.ORIGINAL_CRYSTALS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "recordNames", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "subtractRecords", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "baseAccountValueExtractor", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "premiumAccountValueExtractor", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "detailsValuesExtractors", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "capsToBeChecked", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "paramName", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "label", 
      "type": "_wulf.ResAccessor"
    }, 
    {
      "name": "modifiers", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "showZeroValue", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "currencyType", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### frontline.gui.financial_report_packers.RANK_BONUS_XP

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "recordNames", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "subtractRecords", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "baseAccountValueExtractor", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "premiumAccountValueExtractor", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "detailsValuesExtractors", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "capsToBeChecked", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "paramName", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "label", 
      "type": "_wulf.ResAccessor"
    }, 
    {
      "name": "modifiers", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "showZeroValue", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "currencyType", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.RecordsIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_indexes", 
    "_rebuild", 
    "_seq", 
    "_sum", 
    "addRecords", 
    "findRecord", 
    "getFactor", 
    "getRecord", 
    "next"
  ], 
  "bases": [
    "gui.battle_results.reusable.records.ResultRecord"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.RecordsIterator._rebuild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.RecordsIterator"
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.RecordsIterator._sum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.RecordsIterator"
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.RecordsIterator.addRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.RecordsIterator"
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.RecordsIterator.findRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.RecordsIterator"
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.RecordsIterator.getFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.RecordsIterator"
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.RecordsIterator.getRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.RecordsIterator"
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.RecordsIterator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.RecordsIterator"
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### frontline.gui.financial_report_packers.TOTAL_CRYSTALS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "recordNames", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "subtractRecords", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "baseAccountValueExtractor", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "premiumAccountValueExtractor", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "detailsValuesExtractors", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "capsToBeChecked", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "paramName", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "label", 
      "type": "_wulf.ResAccessor"
    }, 
    {
      "name": "modifiers", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "showZeroValue", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "currencyType", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.getBaseAccountValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.getDirectFreeXpRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.getDirectMoneyRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.getDirectXpRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.getPremiumAccountValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### frontline.gui.financial_report_packers.lzip

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.zip_longest

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip_longest(iter1 [,iter2 [...]], [fillvalue=None]) --> izip_longest object

Return an izip_longest object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the longest iterable in the argument sequence
is exhausted and then it raises StopIteration.  When the shorter iterables
are exhausted, the fillvalue is substituted in their place.  The fillvalue
defaults to None or can be specified by a keyword argument.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.financial_report_packers.zip_longest.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.financial_report_packers.zip_longest"
}

**Additional Topics:** User Interface

## Relationships

- frontline.gui.financial_report_packers - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- frontline.gui.financial_report_packers.CurrencyRecord - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- frontline.gui.financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> frontline.gui.financial_report_packers.CurrencyRecord.capsToBeChecked (Runtime property descriptor)
- frontline.gui.financial_report_packers.CurrencyRecord - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.CurrencyRecord._make (Runtime class dictionary)
- frontline.gui.financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> frontline.gui.financial_report_packers.CurrencyRecord.premiumAccountValueExtractor (Runtime property descriptor)
- frontline.gui.financial_report_packers.CurrencyRecord - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.CurrencyRecord._replace (Runtime class dictionary)
- frontline.gui.financial_report_packers.CurrencyRecord - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.CurrencyRecord._asdict (Runtime class dictionary)
- frontline.gui.financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> frontline.gui.financial_report_packers.CurrencyRecord.subtractRecords (Runtime property descriptor)
- frontline.gui.financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> frontline.gui.financial_report_packers.CurrencyRecord.modifiers (Runtime property descriptor)
- frontline.gui.financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> frontline.gui.financial_report_packers.CurrencyRecord.baseAccountValueExtractor (Runtime property descriptor)
- frontline.gui.financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> frontline.gui.financial_report_packers.CurrencyRecord.showZeroValue (Runtime property descriptor)
- frontline.gui.financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> frontline.gui.financial_report_packers.CurrencyRecord.label (Runtime property descriptor)
- frontline.gui.financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> frontline.gui.financial_report_packers.CurrencyRecord.detailsValuesExtractors (Runtime property descriptor)
- frontline.gui.financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> frontline.gui.financial_report_packers.CurrencyRecord.paramName (Runtime property descriptor)
- frontline.gui.financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> frontline.gui.financial_report_packers.CurrencyRecord.currencyType (Runtime property descriptor)
- frontline.gui.financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> frontline.gui.financial_report_packers.CurrencyRecord.recordNames (Runtime property descriptor)
- frontline.gui.financial_report_packers.FinancialRecordValues - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- frontline.gui.financial_report_packers.FinancialRecordValues - **DECLARES_PROPERTY** -> frontline.gui.financial_report_packers.FinancialRecordValues.premiumAccountValue (Runtime property descriptor)
- frontline.gui.financial_report_packers.FinancialRecordValues - **DECLARES_PROPERTY** -> frontline.gui.financial_report_packers.FinancialRecordValues.baseAccountValueWithWotPlus (Runtime property descriptor)
- frontline.gui.financial_report_packers.FinancialRecordValues - **DECLARES_PROPERTY** -> frontline.gui.financial_report_packers.FinancialRecordValues.baseAccountValue (Runtime property descriptor)
- frontline.gui.financial_report_packers.FinancialRecordValues - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.FinancialRecordValues._make (Runtime class dictionary)
- frontline.gui.financial_report_packers.FinancialRecordValues - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.FinancialRecordValues._replace (Runtime class dictionary)
- frontline.gui.financial_report_packers.FinancialRecordValues - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.FinancialRecordValues._asdict (Runtime class dictionary)
- frontline.gui.financial_report_packers.FinancialRecordValues - **DECLARES_PROPERTY** -> frontline.gui.financial_report_packers.FinancialRecordValues.extraValue (Runtime property descriptor)
- frontline.gui.financial_report_packers.FinancialRecordValues - **DECLARES_PROPERTY** -> frontline.gui.financial_report_packers.FinancialRecordValues.additionalValue (Runtime property descriptor)
- frontline.gui.financial_report_packers.FinancialRecordValues - **DECLARES_PROPERTY** -> frontline.gui.financial_report_packers.FinancialRecordValues.premiumAccountValueWithWotPlus (Runtime property descriptor)
- frontline.gui.financial_report_packers.FrontlineGoldStatisticsPacker - **INHERITS** -> frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker (Runtime class __bases__)
- frontline.gui.financial_report_packers.FrontlineGoldStatisticsPacker - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.FrontlineGoldStatisticsPacker._getExtractors (Runtime class dictionary)
- frontline.gui.financial_report_packers.FrontlineXpDetailsPacker - **INHERITS** -> frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker (Runtime class __bases__)
- frontline.gui.financial_report_packers.FrontlineXpDetailsPacker - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.FrontlineXpDetailsPacker._getExtractors (Runtime class dictionary)
- frontline.gui.financial_report_packers.FrontlineFreeXpDetailsPacker - **INHERITS** -> frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker (Runtime class __bases__)
- frontline.gui.financial_report_packers.FrontlineFreeXpDetailsPacker - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.FrontlineFreeXpDetailsPacker._getExtractors (Runtime class dictionary)
- frontline.gui.financial_report_packers.FrontlineCrystalsDetailsPacker - **INHERITS** -> frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker (Runtime class __bases__)
- frontline.gui.financial_report_packers.FrontlineCrystalsDetailsPacker - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.FrontlineCrystalsDetailsPacker._getExtractors (Runtime class dictionary)
- frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)
- frontline.gui.financial_report_packers - **IMPORTS** -> gui.battle_results.presenters.packers.economics.free_xp_records (Runtime module namespace reference)
- frontline.gui.financial_report_packers.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- frontline.gui.financial_report_packers.CurrenciesConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.financial_report_packers.FrontlineCreditsStatisticsPacker - **INHERITS** -> frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker (Runtime class __bases__)
- frontline.gui.financial_report_packers.FrontlineCreditsStatisticsPacker - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.FrontlineCreditsStatisticsPacker._getExtractors (Runtime class dictionary)
- frontline.gui.financial_report_packers - **IMPORTS** -> gui.battle_results.presenters.packers.economics.credits_records (Runtime module namespace reference)
- frontline.gui.financial_report_packers - **IMPORTS** -> gui.battle_results.presenters.packers.economics.xp_records (Runtime module namespace reference)
- frontline.gui.financial_report_packers - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- frontline.gui.financial_report_packers - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- frontline.gui.financial_report_packers - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- frontline.gui.financial_report_packers.zip_longest - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.financial_report_packers.zip_longest - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.zip_longest.next (Runtime class dictionary)
- frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker.packModel (Runtime class dictionary)
- frontline.gui.financial_report_packers - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- frontline.gui.financial_report_packers - **IMPORTS** -> gui.battle_results.presenters.packers.economics.gold_records (Runtime module namespace reference)
- frontline.gui.financial_report_packers.RecordsIterator - **INHERITS** -> gui.battle_results.reusable.records.ResultRecord (Runtime class __bases__)
- frontline.gui.financial_report_packers.RecordsIterator - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.RecordsIterator._rebuild (Runtime class dictionary)
- frontline.gui.financial_report_packers.RecordsIterator - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.RecordsIterator.findRecord (Runtime class dictionary)
- frontline.gui.financial_report_packers.RecordsIterator - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.RecordsIterator.getRecord (Runtime class dictionary)
- frontline.gui.financial_report_packers.RecordsIterator - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.RecordsIterator.next (Runtime class dictionary)
- frontline.gui.financial_report_packers.RecordsIterator - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.RecordsIterator._sum (Runtime class dictionary)
- frontline.gui.financial_report_packers.RecordsIterator - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.RecordsIterator.getFactor (Runtime class dictionary)
- frontline.gui.financial_report_packers.RecordsIterator - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.RecordsIterator.addRecords (Runtime class dictionary)
- frontline.gui.financial_report_packers - **IMPORTS** -> gui.battle_results.presenters.packers.economics.common_records (Runtime module namespace reference)
- frontline.gui.financial_report_packers.DetailedCurrencyPacker - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.ICurrencyPacker (Runtime class __bases__)
- frontline.gui.financial_report_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.DetailedCurrencyPacker._createRecordModel (Runtime class dictionary)
- frontline.gui.financial_report_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.DetailedCurrencyPacker._packAdditionalValues (Runtime class dictionary)
- frontline.gui.financial_report_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.DetailedCurrencyPacker.packModel (Runtime class dictionary)
- frontline.gui.financial_report_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.DetailedCurrencyPacker._getExtractors (Runtime class dictionary)
- frontline.gui.financial_report_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.DetailedCurrencyPacker._getValues (Runtime class dictionary)
- frontline.gui.financial_report_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.DetailedCurrencyPacker._packGroup (Runtime class dictionary)
- frontline.gui.financial_report_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.DetailedCurrencyPacker._fillRecords (Runtime class dictionary)
- frontline.gui.financial_report_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> frontline.gui.financial_report_packers.DetailedCurrencyPacker._getEarnedConfig (Runtime class dictionary)