# config_schemas.umg

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/config_schemas.umg
- **Objects:** 9
- **Updated:** 2026-12-02 10:58:49

## Objects

### config_schemas.umg

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/config_schemas/umg.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "GameParamsSchema", 
    "WeightModel", 
    "WeightsModel", 
    "_weightSchema", 
    "absolute_import", 
    "fields", 
    "models", 
    "schemas", 
    "typing", 
    "umgEventsConfigSchema", 
    "umgMissionsConfigSchema", 
    "validate"
  ]
}

**Additional Topics:** Resources and Configuration

### config_schemas.umg.GameParamsSchema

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

### config_schemas.umg.GameParamsSchema.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "config_schemas.umg.GameParamsSchema"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration

### config_schemas.umg.GameParamsSchema.gpKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "config_schemas.umg.GameParamsSchema"
}

**Additional Topics:** Resources and Configuration

### config_schemas.umg.WeightModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_reprArgs", 
    "name", 
    "weight"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration

### config_schemas.umg.WeightModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "config_schemas.umg.WeightModel"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration

### config_schemas.umg.WeightsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_reprArgs", 
    "_weightByName", 
    "getWeightByName", 
    "weights"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration

### config_schemas.umg.WeightsModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "config_schemas.umg.WeightsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration

### config_schemas.umg.WeightsModel.getWeightByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "config_schemas.umg.WeightsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration

## Relationships

- config_schemas.umg - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- config_schemas.umg - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- config_schemas.umg.WeightModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- config_schemas.umg.WeightModel - **DECLARES_METHOD** -> config_schemas.umg.WeightModel._reprArgs (Runtime class dictionary)
- config_schemas.umg.WeightsModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- config_schemas.umg.WeightsModel - **DECLARES_METHOD** -> config_schemas.umg.WeightsModel._reprArgs (Runtime class dictionary)
- config_schemas.umg.WeightsModel - **DECLARES_METHOD** -> config_schemas.umg.WeightsModel.getWeightByName (Runtime class dictionary)
- config_schemas.umg - **IMPORTS** -> typing (Runtime module namespace reference)
- config_schemas.umg.GameParamsSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- config_schemas.umg.GameParamsSchema - **DECLARES_METHOD** -> config_schemas.umg.GameParamsSchema.getModel (Runtime class dictionary)
- config_schemas.umg.GameParamsSchema - **DECLARES_PROPERTY** -> config_schemas.umg.GameParamsSchema.gpKey (Runtime property descriptor)
- config_schemas.umg - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- config_schemas.umg - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)