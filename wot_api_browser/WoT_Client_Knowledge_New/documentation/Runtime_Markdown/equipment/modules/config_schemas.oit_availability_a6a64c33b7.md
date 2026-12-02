# config_schemas.oit_availability

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/config_schemas.oit_availability
- **Objects:** 5
- **Updated:** 2026-12-02 10:58:48

## Objects

### config_schemas.oit_availability

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/config_schemas/oit_availability.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "GameParamsSchema", 
    "OitAvailabilityModel", 
    "absolute_import", 
    "fields", 
    "models", 
    "oitAvailabilitySchema"
  ]
}

**Additional Topics:** Resources and Configuration

### config_schemas.oit_availability.GameParamsSchema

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

### config_schemas.oit_availability.GameParamsSchema.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "config_schemas.oit_availability.GameParamsSchema"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration

### config_schemas.oit_availability.GameParamsSchema.gpKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "config_schemas.oit_availability.GameParamsSchema"
}

**Additional Topics:** Resources and Configuration

### config_schemas.oit_availability.OitAvailabilityModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "high", 
    "low", 
    "medium", 
    "min", 
    "ultra"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration

## Relationships

- config_schemas.oit_availability - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- config_schemas.oit_availability - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- config_schemas.oit_availability.GameParamsSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- config_schemas.oit_availability.GameParamsSchema - **DECLARES_METHOD** -> config_schemas.oit_availability.GameParamsSchema.getModel (Runtime class dictionary)
- config_schemas.oit_availability.GameParamsSchema - **DECLARES_PROPERTY** -> config_schemas.oit_availability.GameParamsSchema.gpKey (Runtime property descriptor)
- config_schemas.oit_availability.OitAvailabilityModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)