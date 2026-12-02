# hints_common.battle.manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/hints_common.battle.manager
- **Objects:** 21
- **Updated:** 2026-12-02 11:18:24

## Objects

### hints_common.battle.manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/hints_common/battle/manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BaseHintsModelsManager", 
    "CommonBattleHintsModelsManager", 
    "CommonHintSchema", 
    "DEFAULT_XML", 
    "HMCType", 
    "_g_manager", 
    "_logger", 
    "absolute_import", 
    "exceptions", 
    "get", 
    "init", 
    "listvalues", 
    "logging", 
    "patched_typing", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### hints_common.battle.manager.BaseHintsModelsManager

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.manager.BaseHintsModelsManager._addToStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.manager.BaseHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.manager.BaseHintsModelsManager._checkSchemaType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.manager.BaseHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.manager.BaseHintsModelsManager._importSchema

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, location)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.manager.BaseHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.manager.BaseHintsModelsManager._register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema, rawHintData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.manager.BaseHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.manager.BaseHintsModelsManager._registerFromXml

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlPath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.manager.BaseHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.manager.BaseHintsModelsManager._validateRegistered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.manager.BaseHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Security and Validation

### hints_common.battle.manager.CommonBattleHintsModelsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addToStorage", 
    "_checkSchemaType", 
    "_hints", 
    "_hintsBySchemas", 
    "get", 
    "getAll", 
    "getBySchema"
  ], 
  "bases": [
    "hints_common.common.manager.BaseHintsModelsManager", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.manager.CommonBattleHintsModelsManager._addToStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.manager.CommonBattleHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.manager.CommonBattleHintsModelsManager._checkSchemaType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.manager.CommonBattleHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.manager.CommonBattleHintsModelsManager.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.manager.CommonBattleHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.manager.CommonBattleHintsModelsManager.getAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.manager.CommonBattleHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.manager.CommonBattleHintsModelsManager.getBySchema

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.manager.CommonBattleHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.manager.CommonHintSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "contextSchema", 
    "propsSchema"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables

### hints_common.battle.manager.DEFAULT_XML

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/hints/battle_hints.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### hints_common.battle.manager.HMCType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### hints_common.battle.manager._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### hints_common.battle.manager.get

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### hints_common.battle.manager.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (schemaTag, defaultSchema)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### hints_common.battle.manager.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- hints_common.battle.manager - **IMPORTS** -> logging (Runtime module namespace reference)
- hints_common.battle.manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- hints_common.battle.manager.BaseHintsModelsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- hints_common.battle.manager.BaseHintsModelsManager - **DECLARES_METHOD** -> hints_common.battle.manager.BaseHintsModelsManager._importSchema (Runtime class dictionary)
- hints_common.battle.manager.BaseHintsModelsManager - **DECLARES_METHOD** -> hints_common.battle.manager.BaseHintsModelsManager._checkSchemaType (Runtime class dictionary)
- hints_common.battle.manager.BaseHintsModelsManager - **DECLARES_METHOD** -> hints_common.battle.manager.BaseHintsModelsManager._registerFromXml (Runtime class dictionary)
- hints_common.battle.manager.BaseHintsModelsManager - **DECLARES_METHOD** -> hints_common.battle.manager.BaseHintsModelsManager._validateRegistered (Runtime class dictionary)
- hints_common.battle.manager.BaseHintsModelsManager - **DECLARES_METHOD** -> hints_common.battle.manager.BaseHintsModelsManager._register (Runtime class dictionary)
- hints_common.battle.manager.BaseHintsModelsManager - **DECLARES_METHOD** -> hints_common.battle.manager.BaseHintsModelsManager._addToStorage (Runtime class dictionary)
- hints_common.battle.manager.CommonBattleHintsModelsManager - **INHERITS** -> hints_common.common.manager.BaseHintsModelsManager (Runtime class __bases__)
- hints_common.battle.manager.CommonBattleHintsModelsManager - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- hints_common.battle.manager.CommonBattleHintsModelsManager - **DECLARES_METHOD** -> hints_common.battle.manager.CommonBattleHintsModelsManager.getBySchema (Runtime class dictionary)
- hints_common.battle.manager.CommonBattleHintsModelsManager - **DECLARES_METHOD** -> hints_common.battle.manager.CommonBattleHintsModelsManager.get (Runtime class dictionary)
- hints_common.battle.manager.CommonBattleHintsModelsManager - **DECLARES_METHOD** -> hints_common.battle.manager.CommonBattleHintsModelsManager._checkSchemaType (Runtime class dictionary)
- hints_common.battle.manager.CommonBattleHintsModelsManager - **DECLARES_METHOD** -> hints_common.battle.manager.CommonBattleHintsModelsManager.getAll (Runtime class dictionary)
- hints_common.battle.manager.CommonBattleHintsModelsManager - **DECLARES_METHOD** -> hints_common.battle.manager.CommonBattleHintsModelsManager._addToStorage (Runtime class dictionary)
- hints_common.battle.manager - **IMPORTS** -> typing (Runtime module namespace reference)
- hints_common.battle.manager - **IMPORTS** -> dict2model.exceptions (Runtime module namespace reference)
- hints_common.battle.manager.CommonHintSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- hints_common.battle.manager - **IMPORTS** -> py2to3.patched_typing (Runtime module namespace reference)