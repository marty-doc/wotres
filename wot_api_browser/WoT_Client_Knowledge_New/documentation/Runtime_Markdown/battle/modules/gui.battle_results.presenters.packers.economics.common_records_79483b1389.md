# gui.battle_results.presenters.packers.economics.common_records

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.presenters.packers.economics.common_records
- **Objects:** 44
- **Updated:** 2026-12-02 11:04:33

## Objects

### gui.battle_results.presenters.packers.economics.common_records

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/presenters/packers/economics/common_records.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AFK_VIOLATION", 
    "AOGAS_FACTOR", 
    "CurrenciesConstants", 
    "CurrencyRecord", 
    "CurrencyRecordsItemModel", 
    "DESERTER_VIOLATION", 
    "R", 
    "SUICIDE_VIOLATION", 
    "ValueModifiers", 
    "_STR_PATH", 
    "getAfkViolation", 
    "getDecreasingBaseAccountFactor", 
    "getDecreasingPremiumAccountFactor", 
    "getDeserterViolation", 
    "getSuicideViolation", 
    "hasAogasFine"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.common_records.AFK_VIOLATION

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

### gui.battle_results.presenters.packers.economics.common_records.AOGAS_FACTOR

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

### gui.battle_results.presenters.packers.economics.common_records.CurrenciesConstants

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

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord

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

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CurrencyRecord object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CurrencyRecord object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord.baseAccountValueExtractor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord.capsToBeChecked

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord.currencyType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord.detailsValuesExtractors

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord.modifiers

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord.paramName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord.premiumAccountValueExtractor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord.recordNames

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord.showZeroValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord.subtractRecords

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel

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

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel.getBaseValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel.getCurrencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel.getDetailedItemRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel.getDetailedItemRecordsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel.getParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel.getPremiumValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel.setBaseValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel.setCurrencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel.setDetailedItemRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel.setParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel.setPremiumValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.common_records.DESERTER_VIOLATION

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

### gui.battle_results.presenters.packers.economics.common_records.R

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

### gui.battle_results.presenters.packers.economics.common_records.SUICIDE_VIOLATION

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

### gui.battle_results.presenters.packers.economics.common_records.ValueModifiers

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

### gui.battle_results.presenters.packers.economics.common_records.ValueModifiers._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.common_records.ValueModifiers"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.common_records._STR_PATH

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

### gui.battle_results.presenters.packers.economics.common_records.getAfkViolation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, __, battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.common_records.getDecreasingBaseAccountFactor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.common_records.getDecreasingPremiumAccountFactor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, recordConfig, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.battle_results.presenters.packers.economics.common_records.getDeserterViolation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, __, battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.common_records.getSuicideViolation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, __, battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.common_records.hasAogasFine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord.capsToBeChecked (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord._make (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord.premiumAccountValueExtractor (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord._replace (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord._asdict (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord.subtractRecords (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord.modifiers (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord.baseAccountValueExtractor (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord.showZeroValue (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord.label (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord.detailsValuesExtractors (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord.paramName (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord.currencyType (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecord.recordNames (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.common_records - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- gui.battle_results.presenters.packers.economics.common_records - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- gui.battle_results.presenters.packers.economics.common_records.ValueModifiers - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.common_records.ValueModifiers - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.common_records.ValueModifiers._member_type_ (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel.setBaseValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel.setDetailedItemRecords (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel.getParamName (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel.getCurrencyType (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel.getPremiumValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel.setCurrencyType (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel.setPremiumValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel.getDetailedItemRecords (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel.setParamName (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel.getDetailedItemRecordsType (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.common_records.CurrencyRecordsItemModel.getBaseValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.common_records - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- gui.battle_results.presenters.packers.economics.common_records - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- gui.battle_results.presenters.packers.economics.common_records.CurrenciesConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)