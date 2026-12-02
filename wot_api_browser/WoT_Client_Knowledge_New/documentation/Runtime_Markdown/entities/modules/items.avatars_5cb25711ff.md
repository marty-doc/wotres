# items.avatars

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/items.avatars
- **Objects:** 14
- **Updated:** 2026-12-02 11:20:05

## Objects

### items.avatars

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/avatars.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "Cache", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "ITEM_DEFS_PATH", 
    "ResMgr", 
    "_xml", 
    "absolute_import", 
    "common_extras", 
    "g_cache", 
    "init"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.avatars.Cache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "commonConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.avatars.Cache.commonConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.avatars.Cache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### items.avatars.IS_CELLAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables

### items.avatars.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### items.avatars.ITEM_DEFS_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### items.avatars.ResMgr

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### items.avatars.ResMgr.addToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ftPath, xml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.avatars.ResMgr"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### items.avatars.ResMgr.findFirstPathOccurrence

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.avatars.ResMgr"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### items.avatars.ResMgr.isInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.avatars.ResMgr"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### items.avatars.ResMgr.openSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.avatars.ResMgr"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, XML and Game Configuration

### items.avatars.ResMgr.purge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.avatars.ResMgr"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### items.avatars.g_cache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_Cache__commonConfig", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "items.avatars.Cache"
}

**Additional Topics:** Equipment and Consumables

### items.avatars.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- items.avatars - **EXPOSES_RUNTIME_INSTANCE** -> items.avatars.Cache (Instance found in module global namespace)
- items.avatars.ResMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.avatars.ResMgr - **DECLARES_METHOD** -> items.avatars.ResMgr.isInCache (Runtime class dictionary)
- items.avatars.ResMgr - **DECLARES_METHOD** -> items.avatars.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- items.avatars.ResMgr - **DECLARES_METHOD** -> items.avatars.ResMgr.openSection (Runtime class dictionary)
- items.avatars.ResMgr - **DECLARES_METHOD** -> items.avatars.ResMgr.purge (Runtime class dictionary)
- items.avatars.ResMgr - **DECLARES_METHOD** -> items.avatars.ResMgr.addToCache (Runtime class dictionary)
- items.avatars.Cache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.avatars.Cache - **DECLARES_PROPERTY** -> items.avatars.Cache.commonConfig (Runtime property descriptor)
- items.avatars - **IMPORTS** -> items._xml (Runtime module namespace reference)
- items.avatars - **IMPORTS** -> items.common_extras (Runtime module namespace reference)