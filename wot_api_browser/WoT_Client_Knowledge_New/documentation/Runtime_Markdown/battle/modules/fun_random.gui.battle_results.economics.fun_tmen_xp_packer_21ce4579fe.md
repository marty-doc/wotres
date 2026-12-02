# fun_random.gui.battle_results.economics.fun_tmen_xp_packer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/fun_random.gui.battle_results.economics.fun_tmen_xp_packer
- **Objects:** 50
- **Updated:** 2026-12-02 10:59:21

## Objects

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/battle_results/economics/fun_tmen_xp_packer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AFK_VIOLATION", 
    "CurrenciesConstants", 
    "CurrencyGroup", 
    "CurrencyPacker", 
    "CurrencyRecord", 
    "DESERTER_VIOLATION", 
    "FunTmenXpPacker", 
    "R", 
    "SUICIDE_VIOLATION", 
    "TOTAL_TMEN_XP", 
    "_STR_PATH", 
    "_getTmenXpValue", 
    "absolute_import", 
    "backport", 
    "chain", 
    "first", 
    "getTotalTMenXPToShow", 
    "isPremiumAdvertisingShown", 
    "partial", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.AFK_VIOLATION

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

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrenciesConstants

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

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup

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

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CurrencyGroup object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CurrencyGroup object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup.records

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker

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

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._CurrencyPacker__packValueModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (valueModel, recordConfig, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._createRecordModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults, records, configs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._fillRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, recordsModel, battleResults, records, recordsConfigs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._getEarnedConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (battleResults, records, configs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._packGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, records, battleResults, recordsConfigsExtractor, sourceConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord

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

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CurrencyRecord object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CurrencyRecord object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.baseAccountValueExtractor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.capsToBeChecked

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.currencyType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.detailsValuesExtractors

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.modifiers

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.paramName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.premiumAccountValueExtractor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.recordNames

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.showZeroValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.subtractRecords

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.DESERTER_VIOLATION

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

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_EARNED", 
    "_TOTAL", 
    "_getEarnedConfig", 
    "_getExtractors", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker._getEarnedConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.R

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

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.SUICIDE_VIOLATION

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

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.TOTAL_TMEN_XP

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

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer._STR_PATH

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

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer._getTmenXpValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (records, _, __, tID, xpList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.chain"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_tmen_xp_packer.chain"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.getTotalTMenXPToShow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.isPremiumAdvertisingShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### fun_random.gui.battle_results.economics.fun_tmen_xp_packer.partial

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

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- fun_random.gui.battle_results.economics.fun_tmen_xp_packer - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.ICurrencyPacker (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._createRecordModel (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._getExtractors (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._getValues (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._packGroup (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._CurrencyPacker__packValueModel (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._fillRecords (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyPacker._getEarnedConfig (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.chain - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.chain.from_iterable (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.chain - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.chain.next (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup._replace (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup._make (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup.label (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup.records (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyGroup._asdict (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrenciesConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.capsToBeChecked (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord._make (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.premiumAccountValueExtractor (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord._replace (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord._asdict (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.subtractRecords (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.modifiers (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.baseAccountValueExtractor (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.showZeroValue (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.label (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.detailsValuesExtractors (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.paramName (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.currencyType (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.CurrencyRecord.recordNames (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker._getEarnedConfig (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_tmen_xp_packer.FunTmenXpPacker._getExtractors (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_tmen_xp_packer - **IMPORTS** -> typing (Runtime module namespace reference)