# holiday_ops.gui.battle_results.economics.financial_report_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/holiday_ops.gui.battle_results.economics.financial_report_packers
- **Objects:** 45
- **Updated:** 2026-12-02 11:18:29

## Objects

### holiday_ops.gui.battle_results.economics.financial_report_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/battle_results/economics/financial_report_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CURRENCY_RECORDS", 
    "CurrenciesConstants", 
    "CurrencyRecord", 
    "CurrencyRecordsItemModel", 
    "HOLIDAY_OPS_CREDITS", 
    "HOLIDAY_OPS_FREE_XP", 
    "HOLIDAY_OPS_XP", 
    "R", 
    "_CAPS", 
    "_STR_PATH", 
    "absolute_import", 
    "getBaseAccountValue", 
    "getPremiumAccountValue", 
    "registerFinancialPackers"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.battle_results.economics.financial_report_packers.CURRENCY_RECORDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CREDITS", 
    "CREDITS_FACTOR", 
    "FREE_XP", 
    "FREE_XP_FACTOR", 
    "XP", 
    "XP_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrenciesConstants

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

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CurrencyRecord object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CurrencyRecord object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord.baseAccountValueExtractor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord.capsToBeChecked

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord.currencyType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord.detailsValuesExtractors

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord.modifiers

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord.paramName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord.premiumAccountValueExtractor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord.recordNames

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord.showZeroValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord.subtractRecords

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel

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

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel.getBaseValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel.getCurrencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel.getDetailedItemRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel.getDetailedItemRecordsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel.getParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel.getPremiumValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel.setBaseValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel.setCurrencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel.setDetailedItemRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel.setParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel.setPremiumValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.HOLIDAY_OPS_CREDITS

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### holiday_ops.gui.battle_results.economics.financial_report_packers.HOLIDAY_OPS_FREE_XP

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

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.battle_results.economics.financial_report_packers.HOLIDAY_OPS_XP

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

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.battle_results.economics.financial_report_packers.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.battle_results.economics.financial_report_packers._CAPS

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

### holiday_ops.gui.battle_results.economics.financial_report_packers._CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.battle_results.economics.financial_report_packers._CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.battle_results.economics.financial_report_packers._CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.battle_results.economics.financial_report_packers._CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.battle_results.economics.financial_report_packers._CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.battle_results.economics.financial_report_packers._CAPS"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.battle_results.economics.financial_report_packers._STR_PATH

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, File System and Packages, User Interface

### holiday_ops.gui.battle_results.economics.financial_report_packers.getBaseAccountValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.battle_results.economics.financial_report_packers.getPremiumAccountValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### holiday_ops.gui.battle_results.economics.financial_report_packers.registerFinancialPackers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord.capsToBeChecked (Runtime property descriptor)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord - **DECLARES_METHOD** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord._make (Runtime class dictionary)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord.premiumAccountValueExtractor (Runtime property descriptor)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord - **DECLARES_METHOD** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord._replace (Runtime class dictionary)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord - **DECLARES_METHOD** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord._asdict (Runtime class dictionary)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord.subtractRecords (Runtime property descriptor)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord.modifiers (Runtime property descriptor)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord.baseAccountValueExtractor (Runtime property descriptor)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord.showZeroValue (Runtime property descriptor)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord.label (Runtime property descriptor)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord.detailsValuesExtractors (Runtime property descriptor)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord.paramName (Runtime property descriptor)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord.currencyType (Runtime property descriptor)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecord.recordNames (Runtime property descriptor)
- holiday_ops.gui.battle_results.economics.financial_report_packers - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel.setBaseValue (Runtime class dictionary)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel.setDetailedItemRecords (Runtime class dictionary)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel.getParamName (Runtime class dictionary)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel.getCurrencyType (Runtime class dictionary)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel.getPremiumValue (Runtime class dictionary)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel.setCurrencyType (Runtime class dictionary)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel._initialize (Runtime class dictionary)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel.setPremiumValue (Runtime class dictionary)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel.getDetailedItemRecords (Runtime class dictionary)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel.setParamName (Runtime class dictionary)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel.getDetailedItemRecordsType (Runtime class dictionary)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> holiday_ops.gui.battle_results.economics.financial_report_packers.CurrencyRecordsItemModel.getBaseValue (Runtime class dictionary)
- holiday_ops.gui.battle_results.economics.financial_report_packers - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- holiday_ops.gui.battle_results.economics.financial_report_packers._CAPS - **DECLARES_METHOD** -> holiday_ops.gui.battle_results.economics.financial_report_packers._CAPS.init (Runtime class dictionary)
- holiday_ops.gui.battle_results.economics.financial_report_packers._CAPS - **DECLARES_METHOD** -> holiday_ops.gui.battle_results.economics.financial_report_packers._CAPS.checkAny (Runtime class dictionary)
- holiday_ops.gui.battle_results.economics.financial_report_packers._CAPS - **DECLARES_METHOD** -> holiday_ops.gui.battle_results.economics.financial_report_packers._CAPS.get (Runtime class dictionary)
- holiday_ops.gui.battle_results.economics.financial_report_packers._CAPS - **DECLARES_METHOD** -> holiday_ops.gui.battle_results.economics.financial_report_packers._CAPS.check (Runtime class dictionary)
- holiday_ops.gui.battle_results.economics.financial_report_packers._CAPS - **DECLARES_METHOD** -> holiday_ops.gui.battle_results.economics.financial_report_packers._CAPS.checkAll (Runtime class dictionary)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CURRENCY_RECORDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.battle_results.economics.financial_report_packers - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- holiday_ops.gui.battle_results.economics.financial_report_packers.CurrenciesConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)