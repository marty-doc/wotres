# bonus_caps_overrides

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/bonus_caps_overrides
- **Objects:** 12
- **Updated:** 2026-12-02 10:57:51

## Objects

### bonus_caps_overrides

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/bonus_caps_overrides.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ALLOWED_ARENA_BONUS_TYPE_CAPS", 
    "ARENA_BONUS_TYPE_NAMES", 
    "BonusCapsConst", 
    "Dict", 
    "Optional", 
    "Set", 
    "SoftException", 
    "TYPE_CHECKING", 
    "_readOperations", 
    "absolute_import", 
    "readBonusCapsOverrides", 
    "viewitems"
  ]
}

### bonus_caps_overrides.BonusCapsConst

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

### bonus_caps_overrides.Dict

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

### bonus_caps_overrides.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bonus_caps_overrides.Dict"
}

### bonus_caps_overrides.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bonus_caps_overrides.Set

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

### bonus_caps_overrides.Set._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bonus_caps_overrides.Set"
}

### bonus_caps_overrides.SoftException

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

### bonus_caps_overrides.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### bonus_caps_overrides._readOperations

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### bonus_caps_overrides.readBonusCapsOverrides

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bonus_caps_overrides.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- bonus_caps_overrides.Set - **INHERITS** -> __builtin__.set (Runtime class __bases__)
- bonus_caps_overrides.Set - **INHERITS** -> typing.MutableSet (Runtime class __bases__)
- bonus_caps_overrides.Set - **DECLARES_METHOD** -> bonus_caps_overrides.Set._gorg (Runtime class dictionary)
- bonus_caps_overrides.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- bonus_caps_overrides.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- bonus_caps_overrides.Dict - **DECLARES_METHOD** -> bonus_caps_overrides.Dict._gorg (Runtime class dictionary)
- bonus_caps_overrides.BonusCapsConst - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- bonus_caps_overrides.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)