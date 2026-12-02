# config_schemas.umg_config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/config_schemas.umg_config
- **Objects:** 8
- **Updated:** 2026-12-02 10:58:49

## Objects

### config_schemas.umg_config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/config_schemas/umg_config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ConfigModel", 
    "GameParamsSchema", 
    "SlideModel", 
    "absolute_import", 
    "fields", 
    "models", 
    "schemas", 
    "slideSchema", 
    "typing", 
    "umgConfigSchema"
  ]
}

**Additional Topics:** Resources and Configuration

### config_schemas.umg_config.ConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_reprArgs", 
    "enableAllDaily", 
    "enableAllWeekly", 
    "enableDailyWeeklyUI", 
    "enablePM3Banner", 
    "slides"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration

### config_schemas.umg_config.ConfigModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "config_schemas.umg_config.ConfigModel"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration

### config_schemas.umg_config.GameParamsSchema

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

**Additional Topics:** Resources and Configuration

### config_schemas.umg_config.GameParamsSchema.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "config_schemas.umg_config.GameParamsSchema"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration

### config_schemas.umg_config.GameParamsSchema.gpKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "config_schemas.umg_config.GameParamsSchema"
}

**Additional Topics:** Resources and Configuration

### config_schemas.umg_config.SlideModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_reprArgs", 
    "enabled", 
    "name", 
    "priority"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration

### config_schemas.umg_config.SlideModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "config_schemas.umg_config.SlideModel"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration

## Relationships

- config_schemas.umg_config - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- config_schemas.umg_config - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- config_schemas.umg_config.GameParamsSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- config_schemas.umg_config.GameParamsSchema - **DECLARES_METHOD** -> config_schemas.umg_config.GameParamsSchema.getModel (Runtime class dictionary)
- config_schemas.umg_config.GameParamsSchema - **DECLARES_PROPERTY** -> config_schemas.umg_config.GameParamsSchema.gpKey (Runtime property descriptor)
- config_schemas.umg_config.ConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- config_schemas.umg_config.ConfigModel - **DECLARES_METHOD** -> config_schemas.umg_config.ConfigModel._reprArgs (Runtime class dictionary)
- config_schemas.umg_config.SlideModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- config_schemas.umg_config.SlideModel - **DECLARES_METHOD** -> config_schemas.umg_config.SlideModel._reprArgs (Runtime class dictionary)
- config_schemas.umg_config - **IMPORTS** -> typing (Runtime module namespace reference)
- config_schemas.umg_config - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)