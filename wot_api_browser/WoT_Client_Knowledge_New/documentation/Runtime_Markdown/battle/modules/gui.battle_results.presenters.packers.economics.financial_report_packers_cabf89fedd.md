# gui.battle_results.presenters.packers.economics.financial_report_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.presenters.packers.economics.financial_report_packers
- **Objects:** 33
- **Updated:** 2026-12-02 11:04:34

## Objects

### gui.battle_results.presenters.packers.economics.financial_report_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/presenters/packers/economics/financial_report_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "AUTO_EQUIP_CRYSTALS", 
    "CreditsStatisticsPacker", 
    "CrystalsDetailsPacker", 
    "DetailedCurrencyPacker", 
    "EVENT_CRYSTALS", 
    "FreeXpDetailsPacker", 
    "GoldStatisticsPacker", 
    "ORIGINAL_CRYSTALS", 
    "TOTAL_CRYSTALS", 
    "XpDetailsPacker", 
    "collectCreditsStatisticsPacker", 
    "collectEarnedXpDetailsPacker", 
    "collectFreeXpDetailsPacker", 
    "common_records", 
    "credits_records", 
    "free_xp_records", 
    "getDirectFreeXpRecords", 
    "getDirectMoneyRecords", 
    "getDirectXpRecords", 
    "gold_records", 
    "xp_records"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.financial_report_packers.AUTO_EQUIP_CRYSTALS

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

### gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker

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

### gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker._getEarnedConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.economics.financial_report_packers.CrystalsDetailsPacker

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.financial_report_packers.CrystalsDetailsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.CrystalsDetailsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker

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

### gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._createRecordModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults, record, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._fillRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, recordsModel, battleResults, records, recordsConfigs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._getEarnedConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (battleResults, record, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._packAdditionalValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model, battleResults, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._packGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, records, battleResults, recordsConfigsExtractor, sourceConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.financial_report_packers.EVENT_CRYSTALS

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker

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

### gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker._getEarnedConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.economics.financial_report_packers.GoldStatisticsPacker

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

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.financial_report_packers.GoldStatisticsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.GoldStatisticsPacker"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.economics.financial_report_packers.ORIGINAL_CRYSTALS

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

### gui.battle_results.presenters.packers.economics.financial_report_packers.TOTAL_CRYSTALS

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

### gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker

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

### gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker._getEarnedConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.economics.financial_report_packers.collectCreditsStatisticsPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.financial_report_packers.collectEarnedXpDetailsPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.financial_report_packers.collectFreeXpDetailsPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.financial_report_packers.getDirectFreeXpRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.financial_report_packers.getDirectMoneyRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.financial_report_packers.getDirectXpRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.battle_results.presenters.packers.economics.financial_report_packers - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- gui.battle_results.presenters.packers.economics.financial_report_packers.CrystalsDetailsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.financial_report_packers.CrystalsDetailsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.financial_report_packers.CrystalsDetailsPacker._getExtractors (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers - **IMPORTS** -> gui.battle_results.presenters.packers.economics.common_records (Runtime module namespace reference)
- gui.battle_results.presenters.packers.economics.financial_report_packers.GoldStatisticsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.financial_report_packers.GoldStatisticsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.financial_report_packers.GoldStatisticsPacker._getExtractors (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers - **IMPORTS** -> gui.battle_results.presenters.packers.economics.free_xp_records (Runtime module namespace reference)
- gui.battle_results.presenters.packers.economics.financial_report_packers - **IMPORTS** -> gui.battle_results.presenters.packers.economics.credits_records (Runtime module namespace reference)
- gui.battle_results.presenters.packers.economics.financial_report_packers - **IMPORTS** -> gui.battle_results.presenters.packers.economics.xp_records (Runtime module namespace reference)
- gui.battle_results.presenters.packers.economics.financial_report_packers - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- gui.battle_results.presenters.packers.economics.financial_report_packers - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- gui.battle_results.presenters.packers.economics.financial_report_packers - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker._getEarnedConfig (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker._getExtractors (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers - **IMPORTS** -> gui.battle_results.presenters.packers.economics.gold_records (Runtime module namespace reference)
- gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker._getEarnedConfig (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker._getExtractors (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker._getEarnedConfig (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker._getExtractors (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.ICurrencyPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._createRecordModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._packAdditionalValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._getExtractors (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._getValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._packGroup (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._fillRecords (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.financial_report_packers.DetailedCurrencyPacker._getEarnedConfig (Runtime class dictionary)