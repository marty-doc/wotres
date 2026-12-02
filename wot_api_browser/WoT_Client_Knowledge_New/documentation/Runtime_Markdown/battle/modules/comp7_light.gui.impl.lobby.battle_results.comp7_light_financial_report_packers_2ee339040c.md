# comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers
- **Objects:** 51
- **Updated:** 2026-12-02 10:58:41

## Objects

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/comp7_light_financial_report_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "COMP7_LIGHT_DESERTER_VIOLATION", 
    "Comp7LightCreditsStatisticsPacker", 
    "Comp7LightFreeXpDetailsPacker", 
    "Comp7LightXpDetailsPacker", 
    "CreditsStatisticsPacker", 
    "CurrenciesConstants", 
    "CurrencyRecord", 
    "CurrencyRecordsItemModel", 
    "FairplayViolations", 
    "FreeXpDetailsPacker", 
    "R", 
    "ValueModifiers", 
    "XpDetailsPacker", 
    "absolute_import", 
    "common_records", 
    "credits_records", 
    "free_xp_records", 
    "getComp7LightDeserterViolation", 
    "xp_records"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.COMP7_LIGHT_DESERTER_VIOLATION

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

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.Comp7LightCreditsStatisticsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_EARNED"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.Comp7LightFreeXpDetailsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_EARNED"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.Comp7LightXpDetailsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_EARNED"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CreditsStatisticsPacker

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

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CreditsStatisticsPacker._getEarnedConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CreditsStatisticsPacker"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CreditsStatisticsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CreditsStatisticsPacker"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Localization and Text

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrenciesConstants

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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord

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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CurrencyRecord object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CurrencyRecord object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.baseAccountValueExtractor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.capsToBeChecked

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.currencyType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.detailsValuesExtractors

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.modifiers

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.paramName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.premiumAccountValueExtractor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.recordNames

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.showZeroValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.subtractRecords

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel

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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getBaseValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getCurrencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getDetailedItemRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getDetailedItemRecordsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getPremiumValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.setBaseValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.setCurrencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.setDetailedItemRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.setParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.setPremiumValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AFK", 
    "AFK_NO_WARNING_MSG", 
    "BR_DESERTER", 
    "COMP7_DESERTER", 
    "COMP7_DESERTER_NO_WARNING_MSG", 
    "COMP7_LIGHT_DESERTER", 
    "DESERTER", 
    "EPIC_DESERTER", 
    "EVENT_AFK", 
    "EVENT_DESERTER", 
    "FUN_RANDOM_AFK", 
    "FUN_RANDOM_AFK_NO_WARNING_MSG", 
    "FUN_RANDOM_DESERTER", 
    "GRINCH_AFK", 
    "GRINCH_DESERTER", 
    "LS_AFK", 
    "LS_AFK_WARNING_MSG", 
    "LS_DESERTER", 
    "SUICIDE", 
    "_FairplayViolations__type2violations", 
    "_FairplayViolations__violation2type", 
    "getViolationType", 
    "getViolationsByType", 
    "setViolationType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations.getViolationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations.getViolationsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations.setViolationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationName, violationType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FreeXpDetailsPacker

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

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FreeXpDetailsPacker._getEarnedConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FreeXpDetailsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FreeXpDetailsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FreeXpDetailsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.R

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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.ValueModifiers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ADD", 
    "MUL", 
    "PROCENT", 
    "SHOW_NEGATIVE_IMPACT", 
    "SUB", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.ValueModifiers._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.ValueModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.XpDetailsPacker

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

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.XpDetailsPacker._getEarnedConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.XpDetailsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.XpDetailsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.XpDetailsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.getComp7LightDeserterViolation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, __, battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.capsToBeChecked (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord._make (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.premiumAccountValueExtractor (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord._replace (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord._asdict (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.subtractRecords (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.modifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.baseAccountValueExtractor (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.showZeroValue (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.label (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.detailsValuesExtractors (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.paramName (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.currencyType (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecord.recordNames (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers - **IMPORTS** -> gui.battle_results.presenters.packers.economics.credits_records (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.XpDetailsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.XpDetailsPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.XpDetailsPacker._getEarnedConfig (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.XpDetailsPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.XpDetailsPacker._getExtractors (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.ValueModifiers - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.ValueModifiers - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.ValueModifiers._member_type_ (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.setBaseValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.setDetailedItemRecords (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getParamName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getCurrencyType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getPremiumValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.setCurrencyType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.setPremiumValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getDetailedItemRecords (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.setParamName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getDetailedItemRecordsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrencyRecordsItemModel.getBaseValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.Comp7LightFreeXpDetailsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.Comp7LightXpDetailsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers - **IMPORTS** -> gui.battle_results.presenters.packers.economics.free_xp_records (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers - **IMPORTS** -> gui.battle_results.presenters.packers.economics.common_records (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers - **IMPORTS** -> gui.battle_results.presenters.packers.economics.xp_records (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FreeXpDetailsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FreeXpDetailsPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FreeXpDetailsPacker._getEarnedConfig (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FreeXpDetailsPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FreeXpDetailsPacker._getExtractors (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.Comp7LightCreditsStatisticsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations.getViolationsByType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations.setViolationType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.FairplayViolations.getViolationType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CreditsStatisticsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CreditsStatisticsPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CreditsStatisticsPacker._getEarnedConfig (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CreditsStatisticsPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CreditsStatisticsPacker._getExtractors (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_financial_report_packers.CurrenciesConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)