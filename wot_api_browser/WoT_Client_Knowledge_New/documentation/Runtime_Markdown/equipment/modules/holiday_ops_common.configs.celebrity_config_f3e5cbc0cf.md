# holiday_ops_common.configs.celebrity_config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops_common.configs.celebrity_config
- **Objects:** 6
- **Updated:** 2026-12-02 11:19:55

## Objects

### holiday_ops_common.configs.celebrity_config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/common/holiday_ops_common/configs/celebrity_config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CelebrityConfig", 
    "CelebrityConsts", 
    "Dict", 
    "absolute_import"
  ]
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.celebrity_config.CelebrityConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_config", 
    "getQuestCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.celebrity_config.CelebrityConfig.getQuestCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.celebrity_config.CelebrityConfig"
}

**Additional Topics:** Missions and Objectives, Resources and Configuration

### holiday_ops_common.configs.celebrity_config.CelebrityConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CONFIG_NAME", 
    "QUEST_COUNT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.celebrity_config.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.configs.celebrity_config.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.configs.celebrity_config.Dict"
}

**Additional Topics:** Resources and Configuration

## Relationships

- holiday_ops_common.configs.celebrity_config.CelebrityConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.celebrity_config.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- holiday_ops_common.configs.celebrity_config.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- holiday_ops_common.configs.celebrity_config.Dict - **DECLARES_METHOD** -> holiday_ops_common.configs.celebrity_config.Dict._gorg (Runtime class dictionary)
- holiday_ops_common.configs.celebrity_config.CelebrityConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.celebrity_config.CelebrityConfig - **DECLARES_METHOD** -> holiday_ops_common.configs.celebrity_config.CelebrityConfig.getQuestCount (Runtime class dictionary)