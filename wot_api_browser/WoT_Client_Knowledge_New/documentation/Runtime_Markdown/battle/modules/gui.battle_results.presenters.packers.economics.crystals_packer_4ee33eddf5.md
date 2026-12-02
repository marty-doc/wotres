# gui.battle_results.presenters.packers.economics.crystals_packer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.presenters.packers.economics.crystals_packer
- **Objects:** 24
- **Updated:** 2026-12-02 11:04:33

## Objects

### gui.battle_results.presenters.packers.economics.crystals_packer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/presenters/packers/economics/crystals_packer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AUTO_EQUIP_CRYSTALS", 
    "CrystalsPacker", 
    "CurrencyGroup", 
    "CurrencyPacker", 
    "EVENT_CRYSTALS", 
    "ORIGINAL_CRYSTALS", 
    "R", 
    "TOTAL_CRYSTALS", 
    "_STR_PATH"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.crystals_packer.AUTO_EQUIP_CRYSTALS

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

### gui.battle_results.presenters.packers.economics.crystals_packer.CrystalsPacker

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.presenters.packers.economics.crystals_packer.CrystalsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CrystalsPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup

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

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CurrencyGroup object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CurrencyGroup object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup.records

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker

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

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._CurrencyPacker__packValueModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (valueModel, recordConfig, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._createRecordModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults, records, configs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._fillRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, recordsModel, battleResults, records, recordsConfigs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._getEarnedConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Progression and Economy

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (battleResults, records, configs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._packGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, records, battleResults, recordsConfigsExtractor, sourceConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, currencyType, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.economics.crystals_packer.EVENT_CRYSTALS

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

### gui.battle_results.presenters.packers.economics.crystals_packer.ORIGINAL_CRYSTALS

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

### gui.battle_results.presenters.packers.economics.crystals_packer.R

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

### gui.battle_results.presenters.packers.economics.crystals_packer.TOTAL_CRYSTALS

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

### gui.battle_results.presenters.packers.economics.crystals_packer._STR_PATH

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

## Relationships

- gui.battle_results.presenters.packers.economics.crystals_packer - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- gui.battle_results.presenters.packers.economics.crystals_packer - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- gui.battle_results.presenters.packers.economics.crystals_packer - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- gui.battle_results.presenters.packers.economics.crystals_packer - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyRecord (Instance found in module global namespace)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup._replace (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup._make (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup.label (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup - **DECLARES_PROPERTY** -> gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup.records (Runtime property descriptor)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyGroup._asdict (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.crystals_packer.CrystalsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.CurrencyPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.crystals_packer.CrystalsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.crystals_packer.CrystalsPacker._getExtractors (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.ICurrencyPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._createRecordModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._getExtractors (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._getValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._packGroup (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._CurrencyPacker__packValueModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._fillRecords (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.economics.crystals_packer.CurrencyPacker._getEarnedConfig (Runtime class dictionary)