# items.readers.gun_readers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.readers.gun_readers
- **Objects:** 9
- **Updated:** 2026-12-02 11:20:16

## Objects

### items.readers.gun_readers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/readers/gun_readers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "IS_EDITOR", 
    "Optional", 
    "ResMgr", 
    "Stun", 
    "TYPE_CHECKING", 
    "Tuple", 
    "_xml", 
    "absolute_import", 
    "component_constants", 
    "gun_components", 
    "readRecoilEffect", 
    "readStunParams", 
    "shared_readers", 
    "stunConfig"
  ]
}

### items.readers.gun_readers.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### items.readers.gun_readers.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.readers.gun_readers.Stun

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "damageDurationCoeff", 
    "damageEffectCoeff", 
    "guaranteedStunDuration", 
    "guaranteedStunEffect", 
    "stunDuration", 
    "stunFactor", 
    "stunRadius"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.readers.gun_readers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### items.readers.gun_readers.Tuple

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
    "__builtin__.tuple"
  ]
}

### items.readers.gun_readers.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.gun_readers.Tuple"
}

### items.readers.gun_readers.readRecoilEffect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects

### items.readers.gun_readers.readStunParams

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- items.readers.gun_readers - **IMPORTS** -> items.readers.shared_readers (Runtime module namespace reference)
- items.readers.gun_readers.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.readers.gun_readers.Tuple - **DECLARES_METHOD** -> items.readers.gun_readers.Tuple._gorg (Runtime class dictionary)
- items.readers.gun_readers.Stun - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.readers.gun_readers - **IMPORTS** -> items._xml (Runtime module namespace reference)
- items.readers.gun_readers - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)
- items.readers.gun_readers - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- items.readers.gun_readers - **IMPORTS** -> items.components.gun_components (Runtime module namespace reference)