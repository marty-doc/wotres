# gui.battle_results.presenters.packers.economics.currency_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.presenters.packers.economics.currency_packers
- **Objects:** 75
- **Updated:** 2026-12-02 11:04:34

## Objects

### gui.battle_results.presenters.packers.economics.currency_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/presenters/packers/economics/currency_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "CurrencyGroup", 
    "CurrencyPacker", 
    "CurrencyRecord", 
    "CurrencyRecordModel", 
    "CurrencyRecordsItemDetailsModel", 
    "CurrencyRecordsItemModel", 
    "DetailedCurrencyPacker", 
    "ICurrencyPacker", 
    "R", 
    "SoftException", 
    "_logger", 
    "fillStringsArray", 
    "first", 
    "logging", 
    "namedtuple", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CurrencyGroup(label, records)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "label", 
    "records"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CurrencyGroup object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CurrencyGroup object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup.records

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ADDITIONAL", 
    "_CurrencyPacker__packValueModel", 
    "_EARNED", 
    "_EXPENSES", 
    "_EXTRACTORS", 
    "_TOTAL", 
    "_createRecordModel", 
    "_fillRecords", 
    "_getEarnedConfig", 
    "_getExtractors", 
    "_getValues", 
    "_packGroup", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.ICurrencyPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._CurrencyPacker__packValueModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (valueModel, recordConfig, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._createRecordModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults, records, configs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._fillRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, recordsModel, battleResults, records, recordsConfigs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._getEarnedConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (battleResults, records, configs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._packGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, records, battleResults, recordsConfigsExtractor, sourceConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord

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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CurrencyRecord object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CurrencyRecord object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.baseAccountValueExtractor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.capsToBeChecked

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.currencyType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.detailsValuesExtractors

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.modifiers

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.paramName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.premiumAccountValueExtractor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.recordNames

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.showZeroValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.subtractRecords

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "firstValue", 
    "getFirstValueType", 
    "getLabel", 
    "getSecondValueType", 
    "secondValue", 
    "setLabel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.firstValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.getFirstValueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.getSecondValueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.secondValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.setLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getItemName", 
    "getItemValue", 
    "setItemName", 
    "setItemValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel.getItemName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel.getItemValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel.setItemName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel.setItemValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel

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

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getBaseValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getCurrencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getDetailedItemRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getDetailedItemRecordsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getPremiumValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.setBaseValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.setCurrencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.setDetailedItemRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.setParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.setPremiumValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._createRecordModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults, record, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._fillRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, recordsModel, battleResults, records, recordsConfigs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._getEarnedConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (battleResults, record, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._packAdditionalValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model, battleResults, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._packGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, records, battleResults, recordsConfigsExtractor, sourceConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.ICurrencyPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.ICurrencyPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.currency_packers.ICurrencyPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.SoftException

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.fillStringsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (strings, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.currency_packers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

## Relationships

- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.capsToBeChecked (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord._make (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.premiumAccountValueExtractor (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord._replace (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord._asdict (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.subtractRecords (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.modifiers (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.baseAccountValueExtractor (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.showZeroValue (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.label (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.detailsValuesExtractors (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.paramName (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.currencyType (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord.recordNames (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup._replace (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup._make (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup.label (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup.records (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyGroup._asdict (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.ICurrencyPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._createRecordModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._getExtractors (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._getValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._packGroup (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._CurrencyPacker__packValueModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._fillRecords (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker._getEarnedConfig (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.setBaseValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.setDetailedItemRecords (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getParamName (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getCurrencyType (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getPremiumValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.setCurrencyType (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.setPremiumValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getDetailedItemRecords (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.setParamName (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getDetailedItemRecordsType (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemModel.getBaseValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.setLabel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.getSecondValueType (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.getFirstValueType (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.getLabel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.secondValue (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordModel.firstValue (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.currency_packers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel.getItemName (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel.setItemValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel.getItemValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecordsItemDetailsModel.setItemName (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.ICurrencyPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._createRecordModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._packAdditionalValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._getExtractors (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._getValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._packGroup (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._fillRecords (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker._getEarnedConfig (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.presenters.packers.economics.currency_packers.ICurrencyPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.currency_packers.ICurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.currency_packers.ICurrencyPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.currency_packers.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)