# dynamic_currencies

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dynamic_currencies
- **Objects:** 11
- **Updated:** 2026-12-02 10:58:55

## Objects

### dynamic_currencies

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dynamic_currencies.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "Dict", 
    "DynamicCurrenciesData", 
    "absolute_import", 
    "g_dynamicCurrenciesData", 
    "getCurrencyCD", 
    "md5"
  ]
}

### dynamic_currencies.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### dynamic_currencies.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dynamic_currencies.Dict"
}

### dynamic_currencies.DynamicCurrenciesData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getData", 
    "isCurrencyCodeCorrect", 
    "loaded", 
    "replaceData", 
    "setData"
  ], 
  "bases": []
}

### dynamic_currencies.DynamicCurrenciesData.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dynamic_currencies.DynamicCurrenciesData"
}

### dynamic_currencies.DynamicCurrenciesData.isCurrencyCodeCorrect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencyCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dynamic_currencies.DynamicCurrenciesData"
}

**Additional Topics:** Progression and Economy

### dynamic_currencies.DynamicCurrenciesData.loaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dynamic_currencies.DynamicCurrenciesData"
}

### dynamic_currencies.DynamicCurrenciesData.replaceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dynamic_currencies.DynamicCurrenciesData"
}

### dynamic_currencies.DynamicCurrenciesData.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dynamic_currencies.DynamicCurrenciesData"
}

### dynamic_currencies.getCurrencyCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currencyCode)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### dynamic_currencies.md5

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Returns a md5 hash object; optionally initialized with a string

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- dynamic_currencies.DynamicCurrenciesData - **DECLARES_METHOD** -> dynamic_currencies.DynamicCurrenciesData.getData (Runtime class dictionary)
- dynamic_currencies.DynamicCurrenciesData - **DECLARES_PROPERTY** -> dynamic_currencies.DynamicCurrenciesData.loaded (Runtime property descriptor)
- dynamic_currencies.DynamicCurrenciesData - **DECLARES_METHOD** -> dynamic_currencies.DynamicCurrenciesData.replaceData (Runtime class dictionary)
- dynamic_currencies.DynamicCurrenciesData - **DECLARES_METHOD** -> dynamic_currencies.DynamicCurrenciesData.isCurrencyCodeCorrect (Runtime class dictionary)
- dynamic_currencies.DynamicCurrenciesData - **DECLARES_METHOD** -> dynamic_currencies.DynamicCurrenciesData.setData (Runtime class dictionary)
- dynamic_currencies.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- dynamic_currencies.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- dynamic_currencies.Dict - **DECLARES_METHOD** -> dynamic_currencies.Dict._gorg (Runtime class dictionary)