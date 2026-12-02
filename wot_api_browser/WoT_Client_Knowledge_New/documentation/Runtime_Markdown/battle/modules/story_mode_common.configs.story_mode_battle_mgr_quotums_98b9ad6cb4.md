# story_mode_common.configs.story_mode_battle_mgr_quotums

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/story_mode_common.configs.story_mode_battle_mgr_quotums
- **Objects:** 9
- **Updated:** 2026-12-02 11:23:04

## Objects

### story_mode_common.configs.story_mode_battle_mgr_quotums

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/common/story_mode_common/configs/story_mode_battle_mgr_quotums.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "GameParamsSchema", 
    "PRIORITY", 
    "QuotumModel", 
    "QuotumsModel", 
    "absolute_import", 
    "exceptions", 
    "fields", 
    "models", 
    "quotumSchema", 
    "quotumsSchema", 
    "schemas", 
    "typing", 
    "validate", 
    "validatePriorityies"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.story_mode_battle_mgr_quotums.GameParamsSchema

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.story_mode_battle_mgr_quotums.GameParamsSchema.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_battle_mgr_quotums.GameParamsSchema"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.story_mode_battle_mgr_quotums.GameParamsSchema.gpKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_common.configs.story_mode_battle_mgr_quotums.GameParamsSchema"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.story_mode_battle_mgr_quotums.PRIORITY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.story_mode_battle_mgr_quotums.PRIORITY._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_battle_mgr_quotums.PRIORITY"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Resources and Configuration

### story_mode_common.configs.story_mode_battle_mgr_quotums.QuotumModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "priority", 
    "quotum"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.story_mode_battle_mgr_quotums.QuotumsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "quotums"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode_common.configs.story_mode_battle_mgr_quotums.validatePriorityies

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, Security and Validation

## Relationships

- story_mode_common.configs.story_mode_battle_mgr_quotums - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- story_mode_common.configs.story_mode_battle_mgr_quotums - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- story_mode_common.configs.story_mode_battle_mgr_quotums.GameParamsSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- story_mode_common.configs.story_mode_battle_mgr_quotums.GameParamsSchema - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_battle_mgr_quotums.GameParamsSchema.getModel (Runtime class dictionary)
- story_mode_common.configs.story_mode_battle_mgr_quotums.GameParamsSchema - **DECLARES_PROPERTY** -> story_mode_common.configs.story_mode_battle_mgr_quotums.GameParamsSchema.gpKey (Runtime property descriptor)
- story_mode_common.configs.story_mode_battle_mgr_quotums.PRIORITY - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- story_mode_common.configs.story_mode_battle_mgr_quotums.PRIORITY - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_battle_mgr_quotums.PRIORITY._member_type_ (Runtime class dictionary)
- story_mode_common.configs.story_mode_battle_mgr_quotums.QuotumModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_battle_mgr_quotums - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode_common.configs.story_mode_battle_mgr_quotums - **IMPORTS** -> dict2model.exceptions (Runtime module namespace reference)
- story_mode_common.configs.story_mode_battle_mgr_quotums - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- story_mode_common.configs.story_mode_battle_mgr_quotums.QuotumsModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_battle_mgr_quotums - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)