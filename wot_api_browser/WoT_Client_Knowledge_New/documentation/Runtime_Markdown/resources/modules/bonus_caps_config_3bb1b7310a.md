# bonus_caps_config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Resources and Configuration
- **Identifier:** REPL://module/bonus_caps_config
- **Objects:** 19
- **Updated:** 2026-12-02 10:57:51

## Objects

### bonus_caps_config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/bonus_caps_config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALLOWED_ARENA_BONUS_TYPE_CAPS", 
    "ARENA_BONUS_TYPE_NAMES", 
    "Dict", 
    "FrozenSet", 
    "Optional", 
    "ResMgr", 
    "SoftException", 
    "_CONFIG_FILE", 
    "_XML_NAMESPACE", 
    "_readArenaTypes", 
    "_readBonuses", 
    "absolute_import", 
    "readConfig", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables

### bonus_caps_config.Dict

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

**Additional Topics:** Equipment and Consumables

### bonus_caps_config.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bonus_caps_config.Dict"
}

**Additional Topics:** Equipment and Consumables

### bonus_caps_config.FrozenSet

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

**Additional Topics:** Equipment and Consumables

### bonus_caps_config.FrozenSet._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bonus_caps_config.FrozenSet"
}

**Additional Topics:** Equipment and Consumables

### bonus_caps_config.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### bonus_caps_config.ResMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addToCache", 
    "findFirstPathOccurrence", 
    "isInCache", 
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### bonus_caps_config.ResMgr.addToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ftPath, xml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bonus_caps_config.ResMgr"
}

**Additional Topics:** Equipment and Consumables

### bonus_caps_config.ResMgr.findFirstPathOccurrence

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bonus_caps_config.ResMgr"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### bonus_caps_config.ResMgr.isInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bonus_caps_config.ResMgr"
}

**Additional Topics:** Equipment and Consumables

### bonus_caps_config.ResMgr.openSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bonus_caps_config.ResMgr"
}

### bonus_caps_config.ResMgr.purge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bonus_caps_config.ResMgr"
}

**Additional Topics:** Equipment and Consumables

### bonus_caps_config.SoftException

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### bonus_caps_config._CONFIG_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/bonus_caps_config.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### bonus_caps_config._XML_NAMESPACE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

xmlns:xmlref

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### bonus_caps_config._readArenaTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### bonus_caps_config._readBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### bonus_caps_config.readConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (verbose=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### bonus_caps_config.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- bonus_caps_config.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- bonus_caps_config.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- bonus_caps_config.Dict - **DECLARES_METHOD** -> bonus_caps_config.Dict._gorg (Runtime class dictionary)
- bonus_caps_config.ResMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- bonus_caps_config.ResMgr - **DECLARES_METHOD** -> bonus_caps_config.ResMgr.isInCache (Runtime class dictionary)
- bonus_caps_config.ResMgr - **DECLARES_METHOD** -> bonus_caps_config.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- bonus_caps_config.ResMgr - **DECLARES_METHOD** -> bonus_caps_config.ResMgr.openSection (Runtime class dictionary)
- bonus_caps_config.ResMgr - **DECLARES_METHOD** -> bonus_caps_config.ResMgr.purge (Runtime class dictionary)
- bonus_caps_config.ResMgr - **DECLARES_METHOD** -> bonus_caps_config.ResMgr.addToCache (Runtime class dictionary)
- bonus_caps_config.FrozenSet - **INHERITS** -> __builtin__.frozenset (Runtime class __bases__)
- bonus_caps_config.FrozenSet - **INHERITS** -> typing.AbstractSet (Runtime class __bases__)
- bonus_caps_config.FrozenSet - **DECLARES_METHOD** -> bonus_caps_config.FrozenSet._gorg (Runtime class dictionary)
- bonus_caps_config.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)