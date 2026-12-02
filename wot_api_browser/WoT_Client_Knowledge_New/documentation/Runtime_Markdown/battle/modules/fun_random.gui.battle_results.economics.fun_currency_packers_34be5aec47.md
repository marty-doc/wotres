# fun_random.gui.battle_results.economics.fun_currency_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/fun_random.gui.battle_results.economics.fun_currency_packers
- **Objects:** 39
- **Updated:** 2026-12-02 10:59:21

## Objects

### fun_random.gui.battle_results.economics.fun_currency_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/battle_results/economics/fun_currency_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "CreditsPacker", 
    "CrystalsPacker", 
    "CurrenciesConstants", 
    "CurrencyGroup", 
    "CurrencyPacker", 
    "FunCreditsPacker", 
    "FunCrystalsPacker", 
    "FunGoldPacker", 
    "FunXpPacker", 
    "GOLD_EVENT_PAYMENTS", 
    "R", 
    "XpPacker", 
    "_STR_PATH", 
    "absolute_import", 
    "first", 
    "getAdvertising", 
    "getDirectMoneyRecords", 
    "isPremiumAdvertisingShown", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.CreditsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ADDITIONAL", 
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker"
  ]
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.economics.fun_currency_packers.CreditsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CreditsPacker"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.battle_results.economics.fun_currency_packers.CrystalsPacker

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
    "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.CrystalsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CrystalsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrenciesConstants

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

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup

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

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CurrencyGroup object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CurrencyGroup object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup.records

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker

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

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._CurrencyPacker__packValueModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (valueModel, recordConfig, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._createRecordModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults, records, configs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._fillRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, recordsModel, battleResults, records, recordsConfigs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._getEarnedConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (battleResults, records, configs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._packGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, records, battleResults, recordsConfigsExtractor, sourceConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.FunCreditsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.credits_packer.CreditsPacker"
  ]
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.economics.fun_currency_packers.FunCreditsPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.FunCreditsPacker"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.economics.fun_currency_packers.FunCrystalsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.crystals_packer.CrystalsPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.FunCrystalsPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.FunCrystalsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.FunGoldPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_EARNED", 
    "_getExtractors", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.FunGoldPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.FunGoldPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.FunGoldPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.FunGoldPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.FunXpPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.xp_packer.XpPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.FunXpPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.FunXpPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.GOLD_EVENT_PAYMENTS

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.R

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

### fun_random.gui.battle_results.economics.fun_currency_packers.XpPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_EXTRACTORS", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.XpPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.economics.fun_currency_packers.XpPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers._STR_PATH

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

### fun_random.gui.battle_results.economics.fun_currency_packers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.getAdvertising

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extractor, record, label, battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.getDirectMoneyRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.economics.fun_currency_packers.isPremiumAdvertisingShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

## Relationships

- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.ICurrencyPacker (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._createRecordModel (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._getExtractors (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._getValues (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._packGroup (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._CurrencyPacker__packValueModel (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._fillRecords (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyPacker._getEarnedConfig (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.FunCrystalsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.crystals_packer.CrystalsPacker (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_currency_packers.FunCrystalsPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_currency_packers.FunCrystalsPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- fun_random.gui.battle_results.economics.fun_currency_packers.FunCreditsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.credits_packer.CreditsPacker (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_currency_packers.FunCreditsPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_currency_packers.FunCreditsPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup._replace (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup._make (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup.label (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup.records (Runtime property descriptor)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_currency_packers.CurrencyGroup._asdict (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.FunXpPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.xp_packer.XpPacker (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_currency_packers.FunXpPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_currency_packers.FunXpPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CreditsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_currency_packers.CreditsPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_currency_packers.CreditsPacker._getExtractors (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.FunGoldPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_currency_packers.FunGoldPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_currency_packers.FunGoldPacker.packModel (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.FunGoldPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_currency_packers.FunGoldPacker._getExtractors (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.battle_results.economics.fun_currency_packers.CrystalsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_currency_packers.CrystalsPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_currency_packers.CrystalsPacker._getExtractors (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.XpPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker (Runtime class __bases__)
- fun_random.gui.battle_results.economics.fun_currency_packers.XpPacker - **DECLARES_METHOD** -> fun_random.gui.battle_results.economics.fun_currency_packers.XpPacker._getExtractors (Runtime class dictionary)
- fun_random.gui.battle_results.economics.fun_currency_packers.CurrenciesConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)