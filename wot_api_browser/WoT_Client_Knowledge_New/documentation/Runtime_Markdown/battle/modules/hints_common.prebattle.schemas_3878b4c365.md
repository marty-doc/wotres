# hints_common.prebattle.schemas

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/hints_common.prebattle.schemas
- **Objects:** 37
- **Updated:** 2026-12-02 11:18:26

## Objects

### hints_common.prebattle.schemas

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/hints_common/prebattle/schemas.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_IDS", 
    "BaseHintModel", 
    "BaseHintSchema", 
    "Boolean", 
    "GameParamsSchema", 
    "HintModel", 
    "HintSchema", 
    "Integer", 
    "List", 
    "PrebattleHintsConfigModel", 
    "Schema", 
    "SoftException", 
    "String", 
    "_BHMType", 
    "absolute_import", 
    "configSchema", 
    "hintSchema", 
    "models", 
    "typing", 
    "validate"
  ]
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.schemas.BaseHintModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_VIEW_CLASS_DELIMITER", 
    "_reprArgs", 
    "hintType", 
    "isEnabledFor", 
    "splitViewClass", 
    "viewClass"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.prebattle.schemas.BaseHintModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.schemas.BaseHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.prebattle.schemas.BaseHintModel.isEnabledFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.schemas.BaseHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.prebattle.schemas.BaseHintModel.splitViewClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.schemas.BaseHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### hints_common.prebattle.schemas.BaseHintSchema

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
    "validateRegistered"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.schemas.BaseHintSchema.validateRegistered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.schemas.BaseHintSchema"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### hints_common.prebattle.schemas.Boolean

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_convert", 
    "_deserialize", 
    "_falseValues", 
    "_serialize", 
    "_trueValues"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.schemas.Boolean._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.schemas.Boolean"
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.schemas.Boolean._deserialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.schemas.Boolean"
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.schemas.Boolean._serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.schemas.Boolean"
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.schemas.GameParamsSchema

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

### hints_common.prebattle.schemas.GameParamsSchema.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.schemas.GameParamsSchema"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.prebattle.schemas.GameParamsSchema.gpKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints_common.prebattle.schemas.GameParamsSchema"
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.schemas.HintModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "arenaBonusTypes", 
    "isEnabledFor"
  ], 
  "bases": [
    "hints_common.prebattle.schemas.BaseHintModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.prebattle.schemas.HintModel.isEnabledFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.schemas.HintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.prebattle.schemas.HintSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "hints_common.prebattle.schemas.BaseHintSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.schemas.Integer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "numberType"
  ], 
  "bases": [
    "dict2model.fields.Number"
  ]
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.schemas.Integer.numberType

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
  "owner_class": "hints_common.prebattle.schemas.Integer"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### hints_common.prebattle.schemas.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_convert", 
    "_deserialize", 
    "_fieldOrSchema", 
    "_serialize"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.schemas.List._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming, skipValidation, converter, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.schemas.List"
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.schemas.List._deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.schemas.List"
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.schemas.List._serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.schemas.List"
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.schemas.PrebattleHintsConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_reprArgs", 
    "battleTimerThreshold", 
    "enabled"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### hints_common.prebattle.schemas.PrebattleHintsConfigModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.schemas.PrebattleHintsConfigModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### hints_common.prebattle.schemas.Schema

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

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.schemas.Schema._deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.schemas.Schema"
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.schemas.Schema._serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.schemas.Schema"
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.schemas.Schema.deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.schemas.Schema"
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.schemas.Schema.serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.schemas.Schema"
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.schemas.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### hints_common.prebattle.schemas.String

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_convert", 
    "_deserialize", 
    "_serialize"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.schemas.String._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.schemas.String"
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.schemas.String._deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.schemas.String"
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.schemas.String._serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.schemas.String"
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.schemas._BHMType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.schemas.hintSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "hints_common.prebattle.schemas.HintSchema"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- hints_common.prebattle.schemas - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- hints_common.prebattle.schemas.List - **INHERITS** -> dict2model.fields.Field (Runtime class __bases__)
- hints_common.prebattle.schemas.List - **DECLARES_METHOD** -> hints_common.prebattle.schemas.List._deserialize (Runtime class dictionary)
- hints_common.prebattle.schemas.List - **DECLARES_METHOD** -> hints_common.prebattle.schemas.List._convert (Runtime class dictionary)
- hints_common.prebattle.schemas.List - **DECLARES_METHOD** -> hints_common.prebattle.schemas.List._serialize (Runtime class dictionary)
- hints_common.prebattle.schemas.PrebattleHintsConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- hints_common.prebattle.schemas.PrebattleHintsConfigModel - **DECLARES_METHOD** -> hints_common.prebattle.schemas.PrebattleHintsConfigModel._reprArgs (Runtime class dictionary)
- hints_common.prebattle.schemas.HintSchema - **INHERITS** -> hints_common.prebattle.schemas.BaseHintSchema (Runtime class __bases__)
- hints_common.prebattle.schemas.Integer - **INHERITS** -> dict2model.fields.Number (Runtime class __bases__)
- hints_common.prebattle.schemas.Integer - **DECLARES_METHOD** -> hints_common.prebattle.schemas.Integer.numberType (Runtime class dictionary)
- hints_common.prebattle.schemas.BaseHintModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- hints_common.prebattle.schemas.BaseHintModel - **DECLARES_METHOD** -> hints_common.prebattle.schemas.BaseHintModel._reprArgs (Runtime class dictionary)
- hints_common.prebattle.schemas.BaseHintModel - **DECLARES_METHOD** -> hints_common.prebattle.schemas.BaseHintModel.splitViewClass (Runtime class dictionary)
- hints_common.prebattle.schemas.BaseHintModel - **DECLARES_METHOD** -> hints_common.prebattle.schemas.BaseHintModel.isEnabledFor (Runtime class dictionary)
- hints_common.prebattle.schemas - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- hints_common.prebattle.schemas.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- hints_common.prebattle.schemas.HintModel - **INHERITS** -> hints_common.prebattle.schemas.BaseHintModel (Runtime class __bases__)
- hints_common.prebattle.schemas.HintModel - **DECLARES_METHOD** -> hints_common.prebattle.schemas.HintModel.isEnabledFor (Runtime class dictionary)
- hints_common.prebattle.schemas.String - **INHERITS** -> dict2model.fields.Field (Runtime class __bases__)
- hints_common.prebattle.schemas.String - **DECLARES_METHOD** -> hints_common.prebattle.schemas.String._deserialize (Runtime class dictionary)
- hints_common.prebattle.schemas.String - **DECLARES_METHOD** -> hints_common.prebattle.schemas.String._convert (Runtime class dictionary)
- hints_common.prebattle.schemas.String - **DECLARES_METHOD** -> hints_common.prebattle.schemas.String._serialize (Runtime class dictionary)
- hints_common.prebattle.schemas.Boolean - **INHERITS** -> dict2model.fields.Field (Runtime class __bases__)
- hints_common.prebattle.schemas.Boolean - **DECLARES_METHOD** -> hints_common.prebattle.schemas.Boolean._deserialize (Runtime class dictionary)
- hints_common.prebattle.schemas.Boolean - **DECLARES_METHOD** -> hints_common.prebattle.schemas.Boolean._convert (Runtime class dictionary)
- hints_common.prebattle.schemas.Boolean - **DECLARES_METHOD** -> hints_common.prebattle.schemas.Boolean._serialize (Runtime class dictionary)
- hints_common.prebattle.schemas - **EXPOSES_RUNTIME_INSTANCE** -> hints_common.prebattle.schemas.HintSchema (Instance found in module global namespace)
- hints_common.prebattle.schemas - **IMPORTS** -> typing (Runtime module namespace reference)
- hints_common.prebattle.schemas.GameParamsSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- hints_common.prebattle.schemas.GameParamsSchema - **DECLARES_METHOD** -> hints_common.prebattle.schemas.GameParamsSchema.getModel (Runtime class dictionary)
- hints_common.prebattle.schemas.GameParamsSchema - **DECLARES_PROPERTY** -> hints_common.prebattle.schemas.GameParamsSchema.gpKey (Runtime property descriptor)
- hints_common.prebattle.schemas.Schema - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- hints_common.prebattle.schemas.Schema - **DECLARES_METHOD** -> hints_common.prebattle.schemas.Schema.deserialize (Runtime class dictionary)
- hints_common.prebattle.schemas.Schema - **DECLARES_METHOD** -> hints_common.prebattle.schemas.Schema.serialize (Runtime class dictionary)
- hints_common.prebattle.schemas.Schema - **DECLARES_METHOD** -> hints_common.prebattle.schemas.Schema._deserialize (Runtime class dictionary)
- hints_common.prebattle.schemas.Schema - **DECLARES_METHOD** -> hints_common.prebattle.schemas.Schema._serialize (Runtime class dictionary)
- hints_common.prebattle.schemas.BaseHintSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- hints_common.prebattle.schemas.BaseHintSchema - **DECLARES_METHOD** -> hints_common.prebattle.schemas.BaseHintSchema.validateRegistered (Runtime class dictionary)