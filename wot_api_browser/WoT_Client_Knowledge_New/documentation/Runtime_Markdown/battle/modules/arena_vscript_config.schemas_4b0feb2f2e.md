# arena_vscript_config.schemas

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/arena_vscript_config.schemas
- **Objects:** 28
- **Updated:** 2026-12-02 10:57:26

## Objects

### arena_vscript_config.schemas

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/arena_vscript_config/schemas.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ASPECT", 
    "ArenaVScriptsModel", 
    "AspectVScriptsModel", 
    "BattleTypesModel", 
    "BattleTypesSchema", 
    "ConfigModel", 
    "IS_CLIENT", 
    "Schema", 
    "VScriptModel", 
    "VScriptParamModel", 
    "_arenaVScriptSchema", 
    "_aspectVScriptSchema", 
    "_defaultAspectVScriptModel", 
    "_getCurrentAspect", 
    "_validateAnyPlanGiven", 
    "_vscriptParamSchema", 
    "_vscriptSchema", 
    "absolute_import", 
    "configSchema", 
    "fields", 
    "models", 
    "typing", 
    "validate"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas.ASPECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas.ArenaVScriptsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_plans", 
    "_preparePlansForLoader", 
    "_reprArgs", 
    "client", 
    "getPlansForLoader", 
    "server"
  ], 
  "bases": [
    "dict2model.extensions.battle_type.BattleTypesModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas.ArenaVScriptsModel._preparePlansForLoader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_vscript_config.schemas.ArenaVScriptsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas.ArenaVScriptsModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_vscript_config.schemas.ArenaVScriptsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas.ArenaVScriptsModel.getPlansForLoader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aspect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_vscript_config.schemas.ArenaVScriptsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas.AspectVScriptsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_reprArgs", 
    "plan"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas.AspectVScriptsModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_vscript_config.schemas.AspectVScriptsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas.BattleTypesModel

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas.BattleTypesModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_vscript_config.schemas.BattleTypesModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas.BattleTypesModel.isSuitableForBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType, gameplayName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_vscript_config.schemas.BattleTypesModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas.BattleTypesSchema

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas.ConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getPlansForLoader", 
    "visualScript"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas.ConfigModel.getPlansForLoader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aspect, arenaBonusType, gameplayName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_vscript_config.schemas.ConfigModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas.Schema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkUnknown", 
    "_deserialize", 
    "_deserializedValidators", 
    "_fields", 
    "_modelClass", 
    "_serialize", 
    "_serializedValidators", 
    "deserialize", 
    "serialize"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas.Schema._deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_vscript_config.schemas.Schema"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas.Schema._serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_vscript_config.schemas.Schema"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas.Schema.deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_vscript_config.schemas.Schema"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas.Schema.serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_vscript_config.schemas.Schema"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas.VScriptModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_reprArgs", 
    "name", 
    "param", 
    "planId"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas.VScriptModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_vscript_config.schemas.VScriptModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas.VScriptParamModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_reprArgs", 
    "name", 
    "value"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas.VScriptParamModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_vscript_config.schemas.VScriptParamModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas._arenaVScriptSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "dict2model.extensions.battle_type.BattleTypesSchema"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas._defaultAspectVScriptModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas._getCurrentAspect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### arena_vscript_config.schemas._validateAnyPlanGiven

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Security and Validation

## Relationships

- arena_vscript_config.schemas.ArenaVScriptsModel - **INHERITS** -> dict2model.extensions.battle_type.BattleTypesModel (Runtime class __bases__)
- arena_vscript_config.schemas.ArenaVScriptsModel - **DECLARES_METHOD** -> arena_vscript_config.schemas.ArenaVScriptsModel._reprArgs (Runtime class dictionary)
- arena_vscript_config.schemas.ArenaVScriptsModel - **DECLARES_METHOD** -> arena_vscript_config.schemas.ArenaVScriptsModel._preparePlansForLoader (Runtime class dictionary)
- arena_vscript_config.schemas.ArenaVScriptsModel - **DECLARES_METHOD** -> arena_vscript_config.schemas.ArenaVScriptsModel.getPlansForLoader (Runtime class dictionary)
- arena_vscript_config.schemas - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- arena_vscript_config.schemas - **EXPOSES_RUNTIME_INSTANCE** -> dict2model.extensions.battle_type.BattleTypesSchema (Instance found in module global namespace)
- arena_vscript_config.schemas.ConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- arena_vscript_config.schemas.ConfigModel - **DECLARES_METHOD** -> arena_vscript_config.schemas.ConfigModel.getPlansForLoader (Runtime class dictionary)
- arena_vscript_config.schemas.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_vscript_config.schemas.AspectVScriptsModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- arena_vscript_config.schemas.AspectVScriptsModel - **DECLARES_METHOD** -> arena_vscript_config.schemas.AspectVScriptsModel._reprArgs (Runtime class dictionary)
- arena_vscript_config.schemas - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- arena_vscript_config.schemas.Schema - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- arena_vscript_config.schemas.Schema - **DECLARES_METHOD** -> arena_vscript_config.schemas.Schema.deserialize (Runtime class dictionary)
- arena_vscript_config.schemas.Schema - **DECLARES_METHOD** -> arena_vscript_config.schemas.Schema.serialize (Runtime class dictionary)
- arena_vscript_config.schemas.Schema - **DECLARES_METHOD** -> arena_vscript_config.schemas.Schema._deserialize (Runtime class dictionary)
- arena_vscript_config.schemas.Schema - **DECLARES_METHOD** -> arena_vscript_config.schemas.Schema._serialize (Runtime class dictionary)
- arena_vscript_config.schemas.BattleTypesSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- arena_vscript_config.schemas.VScriptModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- arena_vscript_config.schemas.VScriptModel - **DECLARES_METHOD** -> arena_vscript_config.schemas.VScriptModel._reprArgs (Runtime class dictionary)
- arena_vscript_config.schemas - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- arena_vscript_config.schemas.VScriptParamModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- arena_vscript_config.schemas.VScriptParamModel - **DECLARES_METHOD** -> arena_vscript_config.schemas.VScriptParamModel._reprArgs (Runtime class dictionary)
- arena_vscript_config.schemas - **IMPORTS** -> typing (Runtime module namespace reference)
- arena_vscript_config.schemas.BattleTypesModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- arena_vscript_config.schemas.BattleTypesModel - **DECLARES_METHOD** -> arena_vscript_config.schemas.BattleTypesModel._reprArgs (Runtime class dictionary)
- arena_vscript_config.schemas.BattleTypesModel - **DECLARES_METHOD** -> arena_vscript_config.schemas.BattleTypesModel.isSuitableForBattleType (Runtime class dictionary)