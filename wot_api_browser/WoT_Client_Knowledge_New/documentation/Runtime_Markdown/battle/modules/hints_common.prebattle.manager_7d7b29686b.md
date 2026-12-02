# hints_common.prebattle.manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/hints_common.prebattle.manager
- **Objects:** 22
- **Updated:** 2026-12-02 11:18:26

## Objects

### hints_common.prebattle.manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/hints_common/prebattle/manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BaseHintSchema", 
    "BaseHintsModelsManager", 
    "PrebattleHintsModelsManager", 
    "_HINTS_XML", 
    "_g_manager", 
    "_logger", 
    "absolute_import", 
    "exceptions", 
    "getInstance", 
    "hintSchema", 
    "init", 
    "logging", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.manager.BaseHintSchema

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
    "validateRegistered"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.manager.BaseHintSchema.validateRegistered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.manager.BaseHintSchema"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### hints_common.prebattle.manager.BaseHintsModelsManager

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

### hints_common.prebattle.manager.BaseHintsModelsManager._addToStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.manager.BaseHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.prebattle.manager.BaseHintsModelsManager._checkSchemaType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.manager.BaseHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.prebattle.manager.BaseHintsModelsManager._importSchema

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, location)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.manager.BaseHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.prebattle.manager.BaseHintsModelsManager._register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema, rawHintData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.manager.BaseHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.prebattle.manager.BaseHintsModelsManager._registerFromXml

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xmlPath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.manager.BaseHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.prebattle.manager.BaseHintsModelsManager._validateRegistered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.manager.BaseHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Security and Validation

### hints_common.prebattle.manager.PrebattleHintsModelsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_addToStorage", 
    "_checkSchemaType", 
    "_validateRegistered", 
    "iterHints"
  ], 
  "bases": [
    "hints_common.common.manager.BaseHintsModelsManager"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.prebattle.manager.PrebattleHintsModelsManager._addToStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.manager.PrebattleHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.prebattle.manager.PrebattleHintsModelsManager._checkSchemaType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.manager.PrebattleHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.prebattle.manager.PrebattleHintsModelsManager._validateRegistered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.manager.PrebattleHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Security and Validation

### hints_common.prebattle.manager.PrebattleHintsModelsManager.iterHints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.manager.PrebattleHintsModelsManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.prebattle.manager._HINTS_XML

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/hints/prebattle_hints.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.manager._g_manager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_hints", 
      "type": "__builtin__.list"
    }
  ], 
  "class": "hints_common.prebattle.manager.PrebattleHintsModelsManager"
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.manager._logger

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

### hints_common.prebattle.manager.getInstance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.manager.hintSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "hints_common.prebattle.schemas.HintSchema"
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.manager.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.manager.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- hints_common.prebattle.manager - **IMPORTS** -> logging (Runtime module namespace reference)
- hints_common.prebattle.manager - **EXPOSES_RUNTIME_INSTANCE** -> hints_common.prebattle.manager.PrebattleHintsModelsManager (Instance found in module global namespace)
- hints_common.prebattle.manager.PrebattleHintsModelsManager - **INHERITS** -> hints_common.common.manager.BaseHintsModelsManager (Runtime class __bases__)
- hints_common.prebattle.manager.PrebattleHintsModelsManager - **DECLARES_METHOD** -> hints_common.prebattle.manager.PrebattleHintsModelsManager.iterHints (Runtime class dictionary)
- hints_common.prebattle.manager.PrebattleHintsModelsManager - **DECLARES_METHOD** -> hints_common.prebattle.manager.PrebattleHintsModelsManager._checkSchemaType (Runtime class dictionary)
- hints_common.prebattle.manager.PrebattleHintsModelsManager - **DECLARES_METHOD** -> hints_common.prebattle.manager.PrebattleHintsModelsManager._validateRegistered (Runtime class dictionary)
- hints_common.prebattle.manager.PrebattleHintsModelsManager - **DECLARES_METHOD** -> hints_common.prebattle.manager.PrebattleHintsModelsManager._addToStorage (Runtime class dictionary)
- hints_common.prebattle.manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- hints_common.prebattle.manager.BaseHintsModelsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- hints_common.prebattle.manager.BaseHintsModelsManager - **DECLARES_METHOD** -> hints_common.prebattle.manager.BaseHintsModelsManager._importSchema (Runtime class dictionary)
- hints_common.prebattle.manager.BaseHintsModelsManager - **DECLARES_METHOD** -> hints_common.prebattle.manager.BaseHintsModelsManager._checkSchemaType (Runtime class dictionary)
- hints_common.prebattle.manager.BaseHintsModelsManager - **DECLARES_METHOD** -> hints_common.prebattle.manager.BaseHintsModelsManager._registerFromXml (Runtime class dictionary)
- hints_common.prebattle.manager.BaseHintsModelsManager - **DECLARES_METHOD** -> hints_common.prebattle.manager.BaseHintsModelsManager._validateRegistered (Runtime class dictionary)
- hints_common.prebattle.manager.BaseHintsModelsManager - **DECLARES_METHOD** -> hints_common.prebattle.manager.BaseHintsModelsManager._register (Runtime class dictionary)
- hints_common.prebattle.manager.BaseHintsModelsManager - **DECLARES_METHOD** -> hints_common.prebattle.manager.BaseHintsModelsManager._addToStorage (Runtime class dictionary)
- hints_common.prebattle.manager - **IMPORTS** -> typing (Runtime module namespace reference)
- hints_common.prebattle.manager - **IMPORTS** -> dict2model.exceptions (Runtime module namespace reference)
- hints_common.prebattle.manager - **EXPOSES_RUNTIME_INSTANCE** -> hints_common.prebattle.schemas.HintSchema (Instance found in module global namespace)
- hints_common.prebattle.manager.BaseHintSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- hints_common.prebattle.manager.BaseHintSchema - **DECLARES_METHOD** -> hints_common.prebattle.manager.BaseHintSchema.validateRegistered (Runtime class dictionary)