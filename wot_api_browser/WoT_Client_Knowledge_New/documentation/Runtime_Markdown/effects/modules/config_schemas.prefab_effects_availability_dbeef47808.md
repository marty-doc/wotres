# config_schemas.prefab_effects_availability

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Visual Effects
- **Identifier:** REPL://module/config_schemas.prefab_effects_availability
- **Objects:** 5
- **Updated:** 2026-12-02 10:58:49

## Objects

### config_schemas.prefab_effects_availability

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/config_schemas/prefab_effects_availability.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "GameParamsSchema", 
    "PrefabEffectsAvailabilityModel", 
    "absolute_import", 
    "fields", 
    "models", 
    "prefabEffectsAvailabilitySchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### config_schemas.prefab_effects_availability.GameParamsSchema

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### config_schemas.prefab_effects_availability.GameParamsSchema.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "config_schemas.prefab_effects_availability.GameParamsSchema"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### config_schemas.prefab_effects_availability.GameParamsSchema.gpKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "config_schemas.prefab_effects_availability.GameParamsSchema"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### config_schemas.prefab_effects_availability.PrefabEffectsAvailabilityModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "enabled", 
    "switchEnabled"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

## Relationships

- config_schemas.prefab_effects_availability - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- config_schemas.prefab_effects_availability.PrefabEffectsAvailabilityModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- config_schemas.prefab_effects_availability - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- config_schemas.prefab_effects_availability.GameParamsSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- config_schemas.prefab_effects_availability.GameParamsSchema - **DECLARES_METHOD** -> config_schemas.prefab_effects_availability.GameParamsSchema.getModel (Runtime class dictionary)
- config_schemas.prefab_effects_availability.GameParamsSchema - **DECLARES_PROPERTY** -> config_schemas.prefab_effects_availability.GameParamsSchema.gpKey (Runtime property descriptor)