# config_schemas

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/config_schemas
- **Objects:** 1
- **Updated:** 2026-12-02 10:58:48

## Objects

### config_schemas

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/config_schemas/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "oit_availability", 
    "prefab_effects_availability", 
    "umg", 
    "umg_config"
  ]
}

**Additional Topics:** Resources and Configuration

## Relationships

- config_schemas - **IMPORTS** -> config_schemas.oit_availability (Runtime module namespace reference)
- config_schemas - **IMPORTS** -> config_schemas.umg (Runtime module namespace reference)
- config_schemas - **IMPORTS** -> config_schemas.prefab_effects_availability (Runtime module namespace reference)
- config_schemas - **IMPORTS** -> config_schemas.umg_config (Runtime module namespace reference)