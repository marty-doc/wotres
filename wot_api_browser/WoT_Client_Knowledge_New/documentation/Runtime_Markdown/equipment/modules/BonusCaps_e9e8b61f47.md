# BonusCaps

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/BonusCaps
- **Objects:** 12
- **Updated:** 2026-12-02 10:56:45

## Objects

### BonusCaps

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/BonusCaps.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BonusCapsConfig", 
    "BonusCapsConst", 
    "Dict", 
    "FrozenSet", 
    "Optional", 
    "Set", 
    "absolute_import"
  ]
}

### BonusCaps.BonusCapsConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BonusCapsConfig__OPERATIONS", 
    "_BonusCapsConfig__config", 
    "_BonusCapsConfig__performOperations", 
    "getModifiedBonusCaps"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### BonusCaps.BonusCapsConfig._BonusCapsConfig__performOperations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType, defaultBonusCaps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BonusCaps.BonusCapsConfig"
}

**Additional Topics:** Missions and Objectives, Resources and Configuration

### BonusCaps.BonusCapsConfig.getModifiedBonusCaps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType, defaultBonusCaps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BonusCaps.BonusCapsConfig"
}

**Additional Topics:** Resources and Configuration

### BonusCaps.BonusCapsConst

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ADD", 
    "CONFIG_NAME", 
    "OVERRIDE", 
    "REMOVE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BonusCaps.Dict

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

### BonusCaps.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BonusCaps.Dict"
}

### BonusCaps.FrozenSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.frozenset", 
    "typing.AbstractSet"
  ]
}

### BonusCaps.FrozenSet._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BonusCaps.FrozenSet"
}

### BonusCaps.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### BonusCaps.Set

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

### BonusCaps.Set._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BonusCaps.Set"
}

## Relationships

- BonusCaps.Set - **INHERITS** -> __builtin__.set (Runtime class __bases__)
- BonusCaps.Set - **INHERITS** -> typing.MutableSet (Runtime class __bases__)
- BonusCaps.Set - **DECLARES_METHOD** -> BonusCaps.Set._gorg (Runtime class dictionary)
- BonusCaps.BonusCapsConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BonusCaps.BonusCapsConfig - **DECLARES_METHOD** -> BonusCaps.BonusCapsConfig.getModifiedBonusCaps (Runtime class dictionary)
- BonusCaps.BonusCapsConfig - **DECLARES_METHOD** -> BonusCaps.BonusCapsConfig._BonusCapsConfig__performOperations (Runtime class dictionary)
- BonusCaps.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- BonusCaps.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- BonusCaps.Dict - **DECLARES_METHOD** -> BonusCaps.Dict._gorg (Runtime class dictionary)
- BonusCaps.FrozenSet - **INHERITS** -> __builtin__.frozenset (Runtime class __bases__)
- BonusCaps.FrozenSet - **INHERITS** -> typing.AbstractSet (Runtime class __bases__)
- BonusCaps.FrozenSet - **DECLARES_METHOD** -> BonusCaps.FrozenSet._gorg (Runtime class dictionary)
- BonusCaps.BonusCapsConst - **INHERITS** -> __builtin__.object (Runtime class __bases__)