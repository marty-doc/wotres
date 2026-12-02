# persistent_data_cache.configs

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Resources and Configuration
- **Identifier:** REPL://module/persistent_data_cache.configs
- **Objects:** 7
- **Updated:** 2026-12-02 11:22:26

## Objects

### persistent_data_cache.configs

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/persistent_data_cache/configs.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "HAS_DEV_RESOURCES", 
    "PDCSettingsModel", 
    "PDC_SETTINGS_KEY", 
    "absolute_import", 
    "createPDCSettings", 
    "fields", 
    "models", 
    "parse", 
    "pdcSettingsSchema", 
    "schemas", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### persistent_data_cache.configs.HAS_DEV_RESOURCES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### persistent_data_cache.configs.PDCSettingsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_reprArgs", 
    "devEnabled", 
    "enabled", 
    "useThread"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### persistent_data_cache.configs.PDCSettingsModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.configs.PDCSettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### persistent_data_cache.configs.PDC_SETTINGS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

persistent_data_cache

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### persistent_data_cache.configs.createPDCSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (scriptsConfig, engineConfig, userPreferences)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### persistent_data_cache.configs.parse

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- persistent_data_cache.configs - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- persistent_data_cache.configs - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- persistent_data_cache.configs.PDCSettingsModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- persistent_data_cache.configs.PDCSettingsModel - **DECLARES_METHOD** -> persistent_data_cache.configs.PDCSettingsModel._reprArgs (Runtime class dictionary)
- persistent_data_cache.configs - **IMPORTS** -> typing (Runtime module namespace reference)
- persistent_data_cache.configs - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)