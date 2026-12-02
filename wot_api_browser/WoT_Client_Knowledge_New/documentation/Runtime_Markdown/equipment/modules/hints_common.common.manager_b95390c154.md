# hints_common.common.manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/hints_common.common.manager
- **Objects:** 19
- **Updated:** 2026-12-02 11:18:25

## Objects

### hints_common.common.manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/hints_common/common/manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BaseHintsModelsManager", 
    "HINTS_TAG", 
    "ResMgr", 
    "SCHEMA_NAME_DELIMITER", 
    "SCHEMA_TAG", 
    "_logger", 
    "_readHintsXml", 
    "absolute_import", 
    "exceptions", 
    "importlib", 
    "logging", 
    "section2dict", 
    "typing"
  ]
}

### hints_common.common.manager.BaseHintsModelsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_addToStorage", 
    "_checkSchemaType", 
    "_defaultSchema", 
    "_importSchema", 
    "_importedSchemas", 
    "_register", 
    "_registerFromXml", 
    "_schemaTag", 
    "_validateRegistered"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### hints_common.common.manager.BaseHintsModelsManager._addToStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.common.manager.BaseHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios

### hints_common.common.manager.BaseHintsModelsManager._checkSchemaType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.common.manager.BaseHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios

### hints_common.common.manager.BaseHintsModelsManager._importSchema

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, location)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.common.manager.BaseHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios

### hints_common.common.manager.BaseHintsModelsManager._register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema, rawHintData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.common.manager.BaseHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios

### hints_common.common.manager.BaseHintsModelsManager._registerFromXml

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlPath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.common.manager.BaseHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios

### hints_common.common.manager.BaseHintsModelsManager._validateRegistered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.common.manager.BaseHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios, Security and Validation

### hints_common.common.manager.HINTS_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hint

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### hints_common.common.manager.ResMgr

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

**Additional Topics:** Resources and Configuration

### hints_common.common.manager.ResMgr.addToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ftPath, xml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.common.manager.ResMgr"
}

**Additional Topics:** Resources and Configuration

### hints_common.common.manager.ResMgr.findFirstPathOccurrence

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.common.manager.ResMgr"
}

**Additional Topics:** File System and Packages, Resources and Configuration

### hints_common.common.manager.ResMgr.isInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.common.manager.ResMgr"
}

**Additional Topics:** Resources and Configuration

### hints_common.common.manager.ResMgr.openSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.common.manager.ResMgr"
}

**Additional Topics:** Resources and Configuration, File System and Packages, XML and Game Configuration

### hints_common.common.manager.ResMgr.purge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.common.manager.ResMgr"
}

**Additional Topics:** Resources and Configuration

### hints_common.common.manager.SCHEMA_NAME_DELIMITER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### hints_common.common.manager.SCHEMA_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

schema

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### hints_common.common.manager._logger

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

**Additional Topics:** Logging and Diagnostics

### hints_common.common.manager._readHintsXml

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- hints_common.common.manager - **IMPORTS** -> logging (Runtime module namespace reference)
- hints_common.common.manager - **IMPORTS** -> importlib (Runtime module namespace reference)
- hints_common.common.manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- hints_common.common.manager.ResMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- hints_common.common.manager.ResMgr - **DECLARES_METHOD** -> hints_common.common.manager.ResMgr.isInCache (Runtime class dictionary)
- hints_common.common.manager.ResMgr - **DECLARES_METHOD** -> hints_common.common.manager.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- hints_common.common.manager.ResMgr - **DECLARES_METHOD** -> hints_common.common.manager.ResMgr.openSection (Runtime class dictionary)
- hints_common.common.manager.ResMgr - **DECLARES_METHOD** -> hints_common.common.manager.ResMgr.purge (Runtime class dictionary)
- hints_common.common.manager.ResMgr - **DECLARES_METHOD** -> hints_common.common.manager.ResMgr.addToCache (Runtime class dictionary)
- hints_common.common.manager.BaseHintsModelsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- hints_common.common.manager.BaseHintsModelsManager - **DECLARES_METHOD** -> hints_common.common.manager.BaseHintsModelsManager._importSchema (Runtime class dictionary)
- hints_common.common.manager.BaseHintsModelsManager - **DECLARES_METHOD** -> hints_common.common.manager.BaseHintsModelsManager._checkSchemaType (Runtime class dictionary)
- hints_common.common.manager.BaseHintsModelsManager - **DECLARES_METHOD** -> hints_common.common.manager.BaseHintsModelsManager._registerFromXml (Runtime class dictionary)
- hints_common.common.manager.BaseHintsModelsManager - **DECLARES_METHOD** -> hints_common.common.manager.BaseHintsModelsManager._validateRegistered (Runtime class dictionary)
- hints_common.common.manager.BaseHintsModelsManager - **DECLARES_METHOD** -> hints_common.common.manager.BaseHintsModelsManager._register (Runtime class dictionary)
- hints_common.common.manager.BaseHintsModelsManager - **DECLARES_METHOD** -> hints_common.common.manager.BaseHintsModelsManager._addToStorage (Runtime class dictionary)
- hints_common.common.manager - **IMPORTS** -> typing (Runtime module namespace reference)
- hints_common.common.manager - **IMPORTS** -> dict2model.exceptions (Runtime module namespace reference)
- hints_common.common.manager - **IMPORTS** -> section2dict (Runtime module namespace reference)