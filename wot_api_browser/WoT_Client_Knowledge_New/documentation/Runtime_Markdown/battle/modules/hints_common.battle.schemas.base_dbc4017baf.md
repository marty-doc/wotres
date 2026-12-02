# hints_common.battle.schemas.base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/hints_common.battle.schemas.base
- **Objects:** 31
- **Updated:** 2026-12-02 11:18:25

## Objects

### hints_common.battle.schemas.base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/hints_common/battle/schemas/base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "BattleTypesModel", 
    "BattleTypesSchema", 
    "CommonHintContextModel", 
    "CommonHintModel", 
    "CommonHintPropsModel", 
    "CommonHintPropsSchema", 
    "CommonHintSchema", 
    "DEFAULT_COMPONENT", 
    "DEFAULT_PRIORITY", 
    "DEFAULT_SCOPE", 
    "HMCContextType", 
    "HMCPropsType", 
    "HMCType", 
    "MAX_PRIORITY", 
    "RESERVED_SCOPES", 
    "SchemaDependentModel", 
    "_logger", 
    "absolute_import", 
    "commonHintContextSchema", 
    "commonHintPropsSchema", 
    "exceptions", 
    "fields", 
    "logging", 
    "models", 
    "patched_typing", 
    "schemas", 
    "typing", 
    "validate", 
    "validateCommonHintPropsModel"
  ]
}

**Additional Topics:** Equipment and Consumables

### hints_common.battle.schemas.base.BattleTypesModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_gameplayByBattleType", 
    "_reprArgs", 
    "battleTypes", 
    "isSuitableForBattleType"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.schemas.base.BattleTypesModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.schemas.base.BattleTypesModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.schemas.base.BattleTypesModel.isSuitableForBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType, gameplayName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.schemas.base.BattleTypesModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.schemas.base.BattleTypesSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables

### hints_common.battle.schemas.base.CommonHintContextModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ctx", 
    "_prepare", 
    "_reprArgs", 
    "create"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.SchemaDependentModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### hints_common.battle.schemas.base.CommonHintContextModel._prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.schemas.base.CommonHintContextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### hints_common.battle.schemas.base.CommonHintContextModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.schemas.base.CommonHintContextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### hints_common.battle.schemas.base.CommonHintContextModel.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.schemas.base.CommonHintContextModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### hints_common.battle.schemas.base.CommonHintModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_prepare", 
    "_reprArgs", 
    "context", 
    "props", 
    "uniqueName", 
    "validate"
  ], 
  "bases": [
    "hints_common.battle.schemas.base.SchemaDependentModel", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.schemas.base.CommonHintModel._prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.schemas.base.CommonHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.schemas.base.CommonHintModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.schemas.base.CommonHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.schemas.base.CommonHintModel.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints_common.battle.schemas.base.CommonHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.schemas.base.CommonHintModel.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType, gameplayName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.schemas.base.CommonHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Security and Validation

### hints_common.battle.schemas.base.CommonHintPropsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_reprArgs", 
    "_uniqueName", 
    "component", 
    "name", 
    "priority", 
    "scope", 
    "skipOverlay", 
    "unique", 
    "uniqueName"
  ], 
  "bases": [
    "dict2model.extensions.battle_type.BattleTypesModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.schemas.base.CommonHintPropsModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.schemas.base.CommonHintPropsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.schemas.base.CommonHintPropsModel.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints_common.battle.schemas.base.CommonHintPropsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.schemas.base.CommonHintPropsSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.extensions.battle_type.BattleTypesSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### hints_common.battle.schemas.base.CommonHintSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "contextSchema", 
    "propsSchema"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables

### hints_common.battle.schemas.base.DEFAULT_COMPONENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battleHint

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### hints_common.battle.schemas.base.DEFAULT_PRIORITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### hints_common.battle.schemas.base.DEFAULT_SCOPE

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### hints_common.battle.schemas.base.HMCContextType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### hints_common.battle.schemas.base.HMCPropsType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### hints_common.battle.schemas.base.HMCType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### hints_common.battle.schemas.base.SchemaDependentModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_prepare", 
    "prepare"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.schemas.base.SchemaDependentModel._prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.schemas.base.SchemaDependentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.schemas.base.SchemaDependentModel.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.battle.schemas.base.SchemaDependentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.battle.schemas.base._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### hints_common.battle.schemas.base.commonHintPropsSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "hints_common.battle.schemas.base.CommonHintPropsSchema"
}

**Additional Topics:** Equipment and Consumables

### hints_common.battle.schemas.base.validateCommonHintPropsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Security and Validation

## Relationships

- hints_common.battle.schemas.base.CommonHintContextModel - **INHERITS** -> hints_common.battle.schemas.base.SchemaDependentModel (Runtime class __bases__)
- hints_common.battle.schemas.base.CommonHintContextModel - **DECLARES_METHOD** -> hints_common.battle.schemas.base.CommonHintContextModel._reprArgs (Runtime class dictionary)
- hints_common.battle.schemas.base.CommonHintContextModel - **DECLARES_METHOD** -> hints_common.battle.schemas.base.CommonHintContextModel._prepare (Runtime class dictionary)
- hints_common.battle.schemas.base.CommonHintContextModel - **DECLARES_METHOD** -> hints_common.battle.schemas.base.CommonHintContextModel.create (Runtime class dictionary)
- hints_common.battle.schemas.base - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- hints_common.battle.schemas.base - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- hints_common.battle.schemas.base - **IMPORTS** -> dict2model.exceptions (Runtime module namespace reference)
- hints_common.battle.schemas.base - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- hints_common.battle.schemas.base - **IMPORTS** -> logging (Runtime module namespace reference)
- hints_common.battle.schemas.base.BattleTypesSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- hints_common.battle.schemas.base.SchemaDependentModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- hints_common.battle.schemas.base.SchemaDependentModel - **DECLARES_METHOD** -> hints_common.battle.schemas.base.SchemaDependentModel._prepare (Runtime class dictionary)
- hints_common.battle.schemas.base.SchemaDependentModel - **DECLARES_METHOD** -> hints_common.battle.schemas.base.SchemaDependentModel.prepare (Runtime class dictionary)
- hints_common.battle.schemas.base - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- hints_common.battle.schemas.base - **EXPOSES_RUNTIME_INSTANCE** -> hints_common.battle.schemas.base.CommonHintPropsSchema (Instance found in module global namespace)
- hints_common.battle.schemas.base.CommonHintPropsSchema - **INHERITS** -> dict2model.extensions.battle_type.BattleTypesSchema (Runtime class __bases__)
- hints_common.battle.schemas.base.CommonHintPropsModel - **INHERITS** -> dict2model.extensions.battle_type.BattleTypesModel (Runtime class __bases__)
- hints_common.battle.schemas.base.CommonHintPropsModel - **DECLARES_METHOD** -> hints_common.battle.schemas.base.CommonHintPropsModel._reprArgs (Runtime class dictionary)
- hints_common.battle.schemas.base.CommonHintPropsModel - **DECLARES_PROPERTY** -> hints_common.battle.schemas.base.CommonHintPropsModel.uniqueName (Runtime property descriptor)
- hints_common.battle.schemas.base - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)
- hints_common.battle.schemas.base - **IMPORTS** -> typing (Runtime module namespace reference)
- hints_common.battle.schemas.base.BattleTypesModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- hints_common.battle.schemas.base.BattleTypesModel - **DECLARES_METHOD** -> hints_common.battle.schemas.base.BattleTypesModel._reprArgs (Runtime class dictionary)
- hints_common.battle.schemas.base.BattleTypesModel - **DECLARES_METHOD** -> hints_common.battle.schemas.base.BattleTypesModel.isSuitableForBattleType (Runtime class dictionary)
- hints_common.battle.schemas.base.CommonHintSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- hints_common.battle.schemas.base.CommonHintModel - **INHERITS** -> hints_common.battle.schemas.base.SchemaDependentModel (Runtime class __bases__)
- hints_common.battle.schemas.base.CommonHintModel - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- hints_common.battle.schemas.base.CommonHintModel - **DECLARES_METHOD** -> hints_common.battle.schemas.base.CommonHintModel._prepare (Runtime class dictionary)
- hints_common.battle.schemas.base.CommonHintModel - **DECLARES_PROPERTY** -> hints_common.battle.schemas.base.CommonHintModel.uniqueName (Runtime property descriptor)
- hints_common.battle.schemas.base.CommonHintModel - **DECLARES_METHOD** -> hints_common.battle.schemas.base.CommonHintModel._reprArgs (Runtime class dictionary)
- hints_common.battle.schemas.base.CommonHintModel - **DECLARES_METHOD** -> hints_common.battle.schemas.base.CommonHintModel.validate (Runtime class dictionary)
- hints_common.battle.schemas.base - **IMPORTS** -> py2to3.patched_typing (Runtime module namespace reference)