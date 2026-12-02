# schema_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/schema_manager
- **Objects:** 21
- **Updated:** 2026-12-02 11:22:40

## Objects

### schema_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/schema_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BaseSchemaManager", 
    "ClientSchemaInfo", 
    "SchemaInfo", 
    "SchemaManager", 
    "_logger", 
    "absolute_import", 
    "clientFilter", 
    "g_SchemaManager", 
    "getSchemaManager", 
    "logging", 
    "typing"
  ]
}

### schema_manager.BaseSchemaManager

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

### schema_manager.BaseSchemaManager._addSchema

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schemaInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "schema_manager.BaseSchemaManager"
}

### schema_manager.BaseSchemaManager.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "schema_manager.BaseSchemaManager"
}

**Additional Topics:** Battle Modes and Scenarios

### schema_manager.BaseSchemaManager.getSchemaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema)

**Attributes and Metadata (JSON):**

{
  "owner_class": "schema_manager.BaseSchemaManager"
}

### schema_manager.BaseSchemaManager.getSchemasInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "schema_manager.BaseSchemaManager"
}

### schema_manager.BaseSchemaManager.getUsedInReplayKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "schema_manager.BaseSchemaManager"
}

**Additional Topics:** Replays and Battle Recording

### schema_manager.BaseSchemaManager.registerSchema

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "schema_manager.BaseSchemaManager"
}

### schema_manager.ClientSchemaInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "skipValidation"
  ], 
  "bases": [
    "game_params_common.base_manager.SchemaInfo"
  ]
}

**Additional Topics:** Client-Server Communication

### schema_manager.SchemaInfo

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

### schema_manager.SchemaManager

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
    "clear", 
    "getModel", 
    "registerSchema", 
    "set", 
    "update", 
    "updateSettings"
  ], 
  "bases": [
    "game_params_common.base_manager.BaseSchemaManager"
  ]
}

### schema_manager.SchemaManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "schema_manager.SchemaManager"
}

### schema_manager.SchemaManager.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "schema_manager.SchemaManager"
}

**Additional Topics:** Battle Modes and Scenarios

### schema_manager.SchemaManager.registerSchema

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "schema_manager.SchemaManager"
}

### schema_manager.SchemaManager.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "schema_manager.SchemaManager"
}

### schema_manager.SchemaManager.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "schema_manager.SchemaManager"
}

### schema_manager.SchemaManager.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "schema_manager.SchemaManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### schema_manager._logger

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

### schema_manager.clientFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (params)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### schema_manager.g_SchemaManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_models", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "schema_manager.SchemaManager"
}

### schema_manager.getSchemaManager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- schema_manager - **IMPORTS** -> logging (Runtime module namespace reference)
- schema_manager.BaseSchemaManager - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- schema_manager.BaseSchemaManager - **DECLARES_METHOD** -> schema_manager.BaseSchemaManager._addSchema (Runtime class dictionary)
- schema_manager.BaseSchemaManager - **DECLARES_METHOD** -> schema_manager.BaseSchemaManager.getModel (Runtime class dictionary)
- schema_manager.BaseSchemaManager - **DECLARES_METHOD** -> schema_manager.BaseSchemaManager.getSchemaInfo (Runtime class dictionary)
- schema_manager.BaseSchemaManager - **DECLARES_METHOD** -> schema_manager.BaseSchemaManager.getSchemasInfo (Runtime class dictionary)
- schema_manager.BaseSchemaManager - **DECLARES_METHOD** -> schema_manager.BaseSchemaManager.registerSchema (Runtime class dictionary)
- schema_manager.BaseSchemaManager - **DECLARES_METHOD** -> schema_manager.BaseSchemaManager.getUsedInReplayKeys (Runtime class dictionary)
- schema_manager - **EXPOSES_RUNTIME_INSTANCE** -> schema_manager.SchemaManager (Instance found in module global namespace)
- schema_manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- schema_manager.ClientSchemaInfo - **INHERITS** -> game_params_common.base_manager.SchemaInfo (Runtime class __bases__)
- schema_manager.SchemaManager - **INHERITS** -> game_params_common.base_manager.BaseSchemaManager (Runtime class __bases__)
- schema_manager.SchemaManager - **DECLARES_METHOD** -> schema_manager.SchemaManager.set (Runtime class dictionary)
- schema_manager.SchemaManager - **DECLARES_METHOD** -> schema_manager.SchemaManager.clear (Runtime class dictionary)
- schema_manager.SchemaManager - **DECLARES_METHOD** -> schema_manager.SchemaManager.getModel (Runtime class dictionary)
- schema_manager.SchemaManager - **DECLARES_METHOD** -> schema_manager.SchemaManager.update (Runtime class dictionary)
- schema_manager.SchemaManager - **DECLARES_METHOD** -> schema_manager.SchemaManager.registerSchema (Runtime class dictionary)
- schema_manager.SchemaManager - **DECLARES_METHOD** -> schema_manager.SchemaManager.updateSettings (Runtime class dictionary)
- schema_manager - **IMPORTS** -> typing (Runtime module namespace reference)
- schema_manager.SchemaInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)