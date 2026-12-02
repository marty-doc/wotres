# persistent_data_cache_common.serializers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/persistent_data_cache_common.serializers
- **Objects:** 9
- **Updated:** 2026-12-02 11:22:27

## Objects

### persistent_data_cache_common.serializers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/persistent_data_cache_common/serializers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ISerializer", 
    "WGPickleSerializer", 
    "absolute_import", 
    "defaultSerializer", 
    "typing", 
    "wg_pickle"
  ]
}

### persistent_data_cache_common.serializers.ISerializer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "deserialize", 
    "rollbackSideEffects", 
    "serialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.serializers.ISerializer.deserialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serializedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.serializers.ISerializer"
}

### persistent_data_cache_common.serializers.ISerializer.rollbackSideEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.serializers.ISerializer"
}

**Additional Topics:** Visual Effects

### persistent_data_cache_common.serializers.ISerializer.serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.serializers.ISerializer"
}

### persistent_data_cache_common.serializers.WGPickleSerializer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "deserialize", 
    "rollbackSideEffects", 
    "serialize"
  ], 
  "bases": [
    "persistent_data_cache_common.serializers.ISerializer"
  ]
}

### persistent_data_cache_common.serializers.WGPickleSerializer.deserialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serializedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.serializers.WGPickleSerializer"
}

### persistent_data_cache_common.serializers.WGPickleSerializer.rollbackSideEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.serializers.WGPickleSerializer"
}

**Additional Topics:** Visual Effects

### persistent_data_cache_common.serializers.WGPickleSerializer.serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.serializers.WGPickleSerializer"
}

## Relationships

- persistent_data_cache_common.serializers.WGPickleSerializer - **INHERITS** -> persistent_data_cache_common.serializers.ISerializer (Runtime class __bases__)
- persistent_data_cache_common.serializers.WGPickleSerializer - **DECLARES_METHOD** -> persistent_data_cache_common.serializers.WGPickleSerializer.deserialize (Runtime class dictionary)
- persistent_data_cache_common.serializers.WGPickleSerializer - **DECLARES_METHOD** -> persistent_data_cache_common.serializers.WGPickleSerializer.rollbackSideEffects (Runtime class dictionary)
- persistent_data_cache_common.serializers.WGPickleSerializer - **DECLARES_METHOD** -> persistent_data_cache_common.serializers.WGPickleSerializer.serialize (Runtime class dictionary)
- persistent_data_cache_common.serializers.ISerializer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.serializers.ISerializer - **DECLARES_METHOD** -> persistent_data_cache_common.serializers.ISerializer.deserialize (Runtime class dictionary)
- persistent_data_cache_common.serializers.ISerializer - **DECLARES_METHOD** -> persistent_data_cache_common.serializers.ISerializer.rollbackSideEffects (Runtime class dictionary)
- persistent_data_cache_common.serializers.ISerializer - **DECLARES_METHOD** -> persistent_data_cache_common.serializers.ISerializer.serialize (Runtime class dictionary)
- persistent_data_cache_common.serializers - **IMPORTS** -> wg_pickle (Runtime module namespace reference)
- persistent_data_cache_common.serializers - **IMPORTS** -> typing (Runtime module namespace reference)