# game_params_common.schema

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/game_params_common.schema
- **Objects:** 15
- **Updated:** 2026-12-02 11:00:03

## Objects

### game_params_common.schema

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/game_params_common/schema.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "GameParamsSchema", 
    "IS_BASEAPP", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "Schema", 
    "SchemaModelClassesType", 
    "SchemaModelType", 
    "ValidatorsType", 
    "absolute_import", 
    "typing"
  ]
}

### game_params_common.schema.GameParamsSchema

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

### game_params_common.schema.GameParamsSchema.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game_params_common.schema.GameParamsSchema"
}

**Additional Topics:** Battle Modes and Scenarios

### game_params_common.schema.GameParamsSchema.gpKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game_params_common.schema.GameParamsSchema"
}

### game_params_common.schema.IS_BASEAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine

### game_params_common.schema.IS_CELLAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine

### game_params_common.schema.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication

### game_params_common.schema.Schema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkUnknown", 
    "_deserialize", 
    "_deserializedValidators", 
    "_fields", 
    "_modelClass", 
    "_serialize", 
    "_serializedValidators", 
    "deserialize", 
    "serialize"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### game_params_common.schema.Schema._deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "game_params_common.schema.Schema"
}

### game_params_common.schema.Schema._serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "game_params_common.schema.Schema"
}

### game_params_common.schema.Schema.deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "game_params_common.schema.Schema"
}

### game_params_common.schema.Schema.serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "game_params_common.schema.Schema"
}

### game_params_common.schema.SchemaModelClassesType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios

### game_params_common.schema.SchemaModelType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios

### game_params_common.schema.ValidatorsType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- game_params_common.schema.GameParamsSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- game_params_common.schema.GameParamsSchema - **DECLARES_METHOD** -> game_params_common.schema.GameParamsSchema.getModel (Runtime class dictionary)
- game_params_common.schema.GameParamsSchema - **DECLARES_PROPERTY** -> game_params_common.schema.GameParamsSchema.gpKey (Runtime property descriptor)
- game_params_common.schema - **IMPORTS** -> typing (Runtime module namespace reference)
- game_params_common.schema.Schema - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- game_params_common.schema.Schema - **DECLARES_METHOD** -> game_params_common.schema.Schema.deserialize (Runtime class dictionary)
- game_params_common.schema.Schema - **DECLARES_METHOD** -> game_params_common.schema.Schema.serialize (Runtime class dictionary)
- game_params_common.schema.Schema - **DECLARES_METHOD** -> game_params_common.schema.Schema._deserialize (Runtime class dictionary)
- game_params_common.schema.Schema - **DECLARES_METHOD** -> game_params_common.schema.Schema._serialize (Runtime class dictionary)