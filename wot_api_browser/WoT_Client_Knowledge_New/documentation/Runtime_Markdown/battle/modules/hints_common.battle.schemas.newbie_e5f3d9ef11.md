# hints_common.battle.schemas.newbie

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/hints_common.battle.schemas.newbie
- **Objects:** 6
- **Updated:** 2026-12-02 11:18:25

## Objects

### hints_common.battle.schemas.newbie

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/hints_common/battle/schemas/newbie.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "GameParamsSchema", 
    "NewbieBattleHintsConfigModel", 
    "absolute_import", 
    "configSchema", 
    "fields", 
    "models"
  ]
}

**Additional Topics:** Equipment and Consumables

### hints_common.battle.schemas.newbie.GameParamsSchema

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

**Additional Topics:** Equipment and Consumables

### hints_common.battle.schemas.newbie.GameParamsSchema.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.schemas.newbie.GameParamsSchema"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.schemas.newbie.GameParamsSchema.gpKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints_common.battle.schemas.newbie.GameParamsSchema"
}

**Additional Topics:** Equipment and Consumables

### hints_common.battle.schemas.newbie.NewbieBattleHintsConfigModel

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### hints_common.battle.schemas.newbie.NewbieBattleHintsConfigModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.schemas.newbie.NewbieBattleHintsConfigModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

## Relationships

- hints_common.battle.schemas.newbie - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- hints_common.battle.schemas.newbie.NewbieBattleHintsConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- hints_common.battle.schemas.newbie.NewbieBattleHintsConfigModel - **DECLARES_METHOD** -> hints_common.battle.schemas.newbie.NewbieBattleHintsConfigModel._reprArgs (Runtime class dictionary)
- hints_common.battle.schemas.newbie - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- hints_common.battle.schemas.newbie.GameParamsSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- hints_common.battle.schemas.newbie.GameParamsSchema - **DECLARES_METHOD** -> hints_common.battle.schemas.newbie.GameParamsSchema.getModel (Runtime class dictionary)
- hints_common.battle.schemas.newbie.GameParamsSchema - **DECLARES_PROPERTY** -> hints_common.battle.schemas.newbie.GameParamsSchema.gpKey (Runtime property descriptor)