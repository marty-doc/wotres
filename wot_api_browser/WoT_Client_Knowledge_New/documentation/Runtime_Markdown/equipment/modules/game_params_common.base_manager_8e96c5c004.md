# game_params_common.base_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/game_params_common.base_manager
- **Objects:** 16
- **Updated:** 2026-12-02 11:00:03

## Objects

### game_params_common.base_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/game_params_common/base_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BaseSchemaManager", 
    "GameParamsSchema", 
    "SchemaInfo", 
    "SoftException", 
    "TSchemaInfo", 
    "_logger", 
    "absolute_import", 
    "listvalues", 
    "logging", 
    "patched_typing", 
    "typing"
  ]
}

### game_params_common.base_manager.BaseSchemaManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addSchema", 
    "_schemas", 
    "_usedInReplaySchemaKeys", 
    "getModel", 
    "getSchemaInfo", 
    "getSchemasInfo", 
    "getUsedInReplayKeys", 
    "registerSchema"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### game_params_common.base_manager.BaseSchemaManager._addSchema

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schemaInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game_params_common.base_manager.BaseSchemaManager"
}

### game_params_common.base_manager.BaseSchemaManager.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game_params_common.base_manager.BaseSchemaManager"
}

**Additional Topics:** Battle Modes and Scenarios

### game_params_common.base_manager.BaseSchemaManager.getSchemaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game_params_common.base_manager.BaseSchemaManager"
}

### game_params_common.base_manager.BaseSchemaManager.getSchemasInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game_params_common.base_manager.BaseSchemaManager"
}

### game_params_common.base_manager.BaseSchemaManager.getUsedInReplayKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game_params_common.base_manager.BaseSchemaManager"
}

**Additional Topics:** Replays and Battle Recording

### game_params_common.base_manager.BaseSchemaManager.registerSchema

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game_params_common.base_manager.BaseSchemaManager"
}

### game_params_common.base_manager.GameParamsSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_gameParamsKey", 
    "getModel", 
    "gpKey", 
    "readers", 
    "usedInReplay"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### game_params_common.base_manager.GameParamsSchema.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game_params_common.base_manager.GameParamsSchema"
}

**Additional Topics:** Battle Modes and Scenarios

### game_params_common.base_manager.GameParamsSchema.gpKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game_params_common.base_manager.GameParamsSchema"
}

### game_params_common.base_manager.SchemaInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "schema"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### game_params_common.base_manager.SoftException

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

### game_params_common.base_manager.TSchemaInfo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### game_params_common.base_manager._logger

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

### game_params_common.base_manager.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- game_params_common.base_manager - **IMPORTS** -> logging (Runtime module namespace reference)
- game_params_common.base_manager.BaseSchemaManager - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- game_params_common.base_manager.BaseSchemaManager - **DECLARES_METHOD** -> game_params_common.base_manager.BaseSchemaManager._addSchema (Runtime class dictionary)
- game_params_common.base_manager.BaseSchemaManager - **DECLARES_METHOD** -> game_params_common.base_manager.BaseSchemaManager.getModel (Runtime class dictionary)
- game_params_common.base_manager.BaseSchemaManager - **DECLARES_METHOD** -> game_params_common.base_manager.BaseSchemaManager.getSchemaInfo (Runtime class dictionary)
- game_params_common.base_manager.BaseSchemaManager - **DECLARES_METHOD** -> game_params_common.base_manager.BaseSchemaManager.getSchemasInfo (Runtime class dictionary)
- game_params_common.base_manager.BaseSchemaManager - **DECLARES_METHOD** -> game_params_common.base_manager.BaseSchemaManager.registerSchema (Runtime class dictionary)
- game_params_common.base_manager.BaseSchemaManager - **DECLARES_METHOD** -> game_params_common.base_manager.BaseSchemaManager.getUsedInReplayKeys (Runtime class dictionary)
- game_params_common.base_manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- game_params_common.base_manager.GameParamsSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- game_params_common.base_manager.GameParamsSchema - **DECLARES_METHOD** -> game_params_common.base_manager.GameParamsSchema.getModel (Runtime class dictionary)
- game_params_common.base_manager.GameParamsSchema - **DECLARES_PROPERTY** -> game_params_common.base_manager.GameParamsSchema.gpKey (Runtime property descriptor)
- game_params_common.base_manager - **IMPORTS** -> typing (Runtime module namespace reference)
- game_params_common.base_manager.SchemaInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- game_params_common.base_manager.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- game_params_common.base_manager - **IMPORTS** -> py2to3.patched_typing (Runtime module namespace reference)