# persistent_data_cache_common.data_providers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/persistent_data_cache_common.data_providers
- **Objects:** 12
- **Updated:** 2026-12-02 11:22:26

## Objects

### persistent_data_cache_common.data_providers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/persistent_data_cache_common/data_providers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "PDProvider", 
    "SoftException", 
    "absolute_import", 
    "getLogger", 
    "typing"
  ]
}

### persistent_data_cache_common.data_providers.PDProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_data", 
    "_factory", 
    "_logger", 
    "_name", 
    "_serializer", 
    "create", 
    "deserialize", 
    "destroy", 
    "get", 
    "getSerializerClass", 
    "isDataCreated", 
    "name", 
    "serialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.data_providers.PDProvider.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.data_providers.PDProvider"
}

### persistent_data_cache_common.data_providers.PDProvider.deserialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serializedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.data_providers.PDProvider"
}

### persistent_data_cache_common.data_providers.PDProvider.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.data_providers.PDProvider"
}

**Additional Topics:** Damage and Destruction

### persistent_data_cache_common.data_providers.PDProvider.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.data_providers.PDProvider"
}

### persistent_data_cache_common.data_providers.PDProvider.getSerializerClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.data_providers.PDProvider"
}

### persistent_data_cache_common.data_providers.PDProvider.isDataCreated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "persistent_data_cache_common.data_providers.PDProvider"
}

### persistent_data_cache_common.data_providers.PDProvider.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "persistent_data_cache_common.data_providers.PDProvider"
}

### persistent_data_cache_common.data_providers.PDProvider.serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.data_providers.PDProvider"
}

### persistent_data_cache_common.data_providers.SoftException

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

**Additional Topics:** Logging and Diagnostics

### persistent_data_cache_common.data_providers.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*names)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

## Relationships

- persistent_data_cache_common.data_providers.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- persistent_data_cache_common.data_providers - **IMPORTS** -> typing (Runtime module namespace reference)
- persistent_data_cache_common.data_providers.PDProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.data_providers.PDProvider - **DECLARES_PROPERTY** -> persistent_data_cache_common.data_providers.PDProvider.name (Runtime property descriptor)
- persistent_data_cache_common.data_providers.PDProvider - **DECLARES_METHOD** -> persistent_data_cache_common.data_providers.PDProvider.deserialize (Runtime class dictionary)
- persistent_data_cache_common.data_providers.PDProvider - **DECLARES_METHOD** -> persistent_data_cache_common.data_providers.PDProvider.get (Runtime class dictionary)
- persistent_data_cache_common.data_providers.PDProvider - **DECLARES_METHOD** -> persistent_data_cache_common.data_providers.PDProvider.create (Runtime class dictionary)
- persistent_data_cache_common.data_providers.PDProvider - **DECLARES_METHOD** -> persistent_data_cache_common.data_providers.PDProvider.serialize (Runtime class dictionary)
- persistent_data_cache_common.data_providers.PDProvider - **DECLARES_PROPERTY** -> persistent_data_cache_common.data_providers.PDProvider.isDataCreated (Runtime property descriptor)
- persistent_data_cache_common.data_providers.PDProvider - **DECLARES_METHOD** -> persistent_data_cache_common.data_providers.PDProvider.destroy (Runtime class dictionary)
- persistent_data_cache_common.data_providers.PDProvider - **DECLARES_METHOD** -> persistent_data_cache_common.data_providers.PDProvider.getSerializerClass (Runtime class dictionary)