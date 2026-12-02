# story_mode_common.configs.sounds_schema

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/story_mode_common.configs.sounds_schema
- **Objects:** 15
- **Updated:** 2026-12-02 11:23:04

## Objects

### story_mode_common.configs.sounds_schema

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/common/story_mode_common/configs/sounds_schema.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "Schema", 
    "SoftException", 
    "SoundModel", 
    "SoundSchema", 
    "String", 
    "_SoundModelType", 
    "absolute_import", 
    "models", 
    "soundSchema", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.sounds_schema.Schema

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.sounds_schema.Schema._deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.sounds_schema.Schema"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.sounds_schema.Schema._serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.sounds_schema.Schema"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.sounds_schema.Schema.deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.sounds_schema.Schema"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.sounds_schema.Schema.serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.sounds_schema.Schema"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.sounds_schema.SoftException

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics, Resources and Configuration

### story_mode_common.configs.sounds_schema.SoundModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "group", 
    "start", 
    "state", 
    "stop"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.sounds_schema.SoundSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.sounds_schema.String

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_convert", 
    "_deserialize", 
    "_serialize"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.sounds_schema.String._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.sounds_schema.String"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.sounds_schema.String._deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.sounds_schema.String"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.sounds_schema.String._serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.sounds_schema.String"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.sounds_schema._SoundModelType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.sounds_schema.soundSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "story_mode_common.configs.sounds_schema.SoundSchema"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

## Relationships

- story_mode_common.configs.sounds_schema - **EXPOSES_RUNTIME_INSTANCE** -> story_mode_common.configs.sounds_schema.SoundSchema (Instance found in module global namespace)
- story_mode_common.configs.sounds_schema.String - **INHERITS** -> dict2model.fields.Field (Runtime class __bases__)
- story_mode_common.configs.sounds_schema.String - **DECLARES_METHOD** -> story_mode_common.configs.sounds_schema.String._deserialize (Runtime class dictionary)
- story_mode_common.configs.sounds_schema.String - **DECLARES_METHOD** -> story_mode_common.configs.sounds_schema.String._convert (Runtime class dictionary)
- story_mode_common.configs.sounds_schema.String - **DECLARES_METHOD** -> story_mode_common.configs.sounds_schema.String._serialize (Runtime class dictionary)
- story_mode_common.configs.sounds_schema - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- story_mode_common.configs.sounds_schema.SoundSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- story_mode_common.configs.sounds_schema.SoundModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.sounds_schema - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode_common.configs.sounds_schema.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- story_mode_common.configs.sounds_schema.Schema - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- story_mode_common.configs.sounds_schema.Schema - **DECLARES_METHOD** -> story_mode_common.configs.sounds_schema.Schema.deserialize (Runtime class dictionary)
- story_mode_common.configs.sounds_schema.Schema - **DECLARES_METHOD** -> story_mode_common.configs.sounds_schema.Schema.serialize (Runtime class dictionary)
- story_mode_common.configs.sounds_schema.Schema - **DECLARES_METHOD** -> story_mode_common.configs.sounds_schema.Schema._deserialize (Runtime class dictionary)
- story_mode_common.configs.sounds_schema.Schema - **DECLARES_METHOD** -> story_mode_common.configs.sounds_schema.Schema._serialize (Runtime class dictionary)