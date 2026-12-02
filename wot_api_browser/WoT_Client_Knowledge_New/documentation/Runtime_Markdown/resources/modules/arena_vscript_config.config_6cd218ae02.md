# arena_vscript_config.config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Resources and Configuration
- **Identifier:** REPL://module/arena_vscript_config.config
- **Objects:** 12
- **Updated:** 2026-12-02 10:57:26

## Objects

### arena_vscript_config.config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/arena_vscript_config/config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ResMgr", 
    "_CONFIG_FILE", 
    "_g_config", 
    "_logger", 
    "_readFromXml", 
    "absolute_import", 
    "configSchema", 
    "getInstance", 
    "init", 
    "logging", 
    "section2dict", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### arena_vscript_config.config.ResMgr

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### arena_vscript_config.config.ResMgr.addToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ftPath, xml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_vscript_config.config.ResMgr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### arena_vscript_config.config.ResMgr.findFirstPathOccurrence

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_vscript_config.config.ResMgr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages

### arena_vscript_config.config.ResMgr.isInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_vscript_config.config.ResMgr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### arena_vscript_config.config.ResMgr.openSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_vscript_config.config.ResMgr"
}

### arena_vscript_config.config.ResMgr.purge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_vscript_config.config.ResMgr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### arena_vscript_config.config._CONFIG_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/arena_vscripts.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### arena_vscript_config.config._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### arena_vscript_config.config._readFromXml

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### arena_vscript_config.config.getInstance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### arena_vscript_config.config.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- arena_vscript_config.config - **IMPORTS** -> logging (Runtime module namespace reference)
- arena_vscript_config.config - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- arena_vscript_config.config.ResMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_vscript_config.config.ResMgr - **DECLARES_METHOD** -> arena_vscript_config.config.ResMgr.isInCache (Runtime class dictionary)
- arena_vscript_config.config.ResMgr - **DECLARES_METHOD** -> arena_vscript_config.config.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- arena_vscript_config.config.ResMgr - **DECLARES_METHOD** -> arena_vscript_config.config.ResMgr.openSection (Runtime class dictionary)
- arena_vscript_config.config.ResMgr - **DECLARES_METHOD** -> arena_vscript_config.config.ResMgr.purge (Runtime class dictionary)
- arena_vscript_config.config.ResMgr - **DECLARES_METHOD** -> arena_vscript_config.config.ResMgr.addToCache (Runtime class dictionary)
- arena_vscript_config.config - **IMPORTS** -> typing (Runtime module namespace reference)
- arena_vscript_config.config - **IMPORTS** -> section2dict (Runtime module namespace reference)