# armor_flashlight_common.server_config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Armor and Protection
- **Identifier:** REPL://module/armor_flashlight_common.server_config
- **Objects:** 6
- **Updated:** 2026-12-02 10:57:26

## Objects

### armor_flashlight_common.server_config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/armor_flashlight_common/server_config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "GameParamsSchema", 
    "ServerConfigModel", 
    "absolute_import", 
    "fields", 
    "models", 
    "serverConfigSchema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### armor_flashlight_common.server_config.GameParamsSchema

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### armor_flashlight_common.server_config.GameParamsSchema.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "armor_flashlight_common.server_config.GameParamsSchema"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### armor_flashlight_common.server_config.GameParamsSchema.gpKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "armor_flashlight_common.server_config.GameParamsSchema"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### armor_flashlight_common.server_config.ServerConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_reprArgs", 
    "enabled"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### armor_flashlight_common.server_config.ServerConfigModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "armor_flashlight_common.server_config.ServerConfigModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

## Relationships

- armor_flashlight_common.server_config - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- armor_flashlight_common.server_config - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- armor_flashlight_common.server_config.GameParamsSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- armor_flashlight_common.server_config.GameParamsSchema - **DECLARES_METHOD** -> armor_flashlight_common.server_config.GameParamsSchema.getModel (Runtime class dictionary)
- armor_flashlight_common.server_config.GameParamsSchema - **DECLARES_PROPERTY** -> armor_flashlight_common.server_config.GameParamsSchema.gpKey (Runtime property descriptor)
- armor_flashlight_common.server_config.ServerConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- armor_flashlight_common.server_config.ServerConfigModel - **DECLARES_METHOD** -> armor_flashlight_common.server_config.ServerConfigModel._reprArgs (Runtime class dictionary)