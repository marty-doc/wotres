# hints_common.prebattle.newbie.schemas

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/hints_common.prebattle.newbie.schemas
- **Objects:** 23
- **Updated:** 2026-12-02 11:18:26

## Objects

### hints_common.prebattle.newbie.schemas

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/hints_common/prebattle/newbie/schemas.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BATTLES_TYPES", 
    "BaseHintModel", 
    "BaseHintSchema", 
    "GameParamsSchema", 
    "HINT_TYPE_PREFIX", 
    "NewbieHintModel", 
    "NewbieHintSchema", 
    "NewbiePrebattleHintsConfigModel", 
    "ValidationError", 
    "ValidationErrorMessage", 
    "absolute_import", 
    "attrgetter", 
    "configSchema", 
    "fields", 
    "hintSchema", 
    "models", 
    "typing", 
    "validate"
  ]
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.newbie.schemas.BaseHintModel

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

### hints_common.prebattle.newbie.schemas.BaseHintModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.newbie.schemas.BaseHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.prebattle.newbie.schemas.BaseHintModel.isEnabledFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.newbie.schemas.BaseHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.prebattle.newbie.schemas.BaseHintModel.splitViewClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.newbie.schemas.BaseHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### hints_common.prebattle.newbie.schemas.BaseHintSchema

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

### hints_common.prebattle.newbie.schemas.BaseHintSchema.validateRegistered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.newbie.schemas.BaseHintSchema"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### hints_common.prebattle.newbie.schemas.GameParamsSchema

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

### hints_common.prebattle.newbie.schemas.GameParamsSchema.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.newbie.schemas.GameParamsSchema"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.prebattle.newbie.schemas.GameParamsSchema.gpKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints_common.prebattle.newbie.schemas.GameParamsSchema"
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.newbie.schemas.HINT_TYPE_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

newbie_hint_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.newbie.schemas.NewbieHintModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_reprArgs", 
    "displayOrder", 
    "isEnabledFor"
  ], 
  "bases": [
    "hints_common.prebattle.schemas.BaseHintModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.prebattle.newbie.schemas.NewbieHintModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.newbie.schemas.NewbieHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.prebattle.newbie.schemas.NewbieHintModel.isEnabledFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.newbie.schemas.NewbieHintModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### hints_common.prebattle.newbie.schemas.NewbieHintSchema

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
    "hints", 
    "validateRegistered"
  ], 
  "bases": [
    "hints_common.prebattle.schemas.BaseHintSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### hints_common.prebattle.newbie.schemas.NewbieHintSchema.validateRegistered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.newbie.schemas.NewbieHintSchema"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### hints_common.prebattle.newbie.schemas.NewbiePrebattleHintsConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_reprArgs", 
    "enabled", 
    "hintDisplayCount"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### hints_common.prebattle.newbie.schemas.NewbiePrebattleHintsConfigModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hints_common.prebattle.newbie.schemas.NewbiePrebattleHintsConfigModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### hints_common.prebattle.newbie.schemas.ValidationError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### hints_common.prebattle.newbie.schemas.ValidationErrorMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_data", 
    "_indicator", 
    "_str", 
    "data"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### hints_common.prebattle.newbie.schemas.ValidationErrorMessage.data

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hints_common.prebattle.newbie.schemas.ValidationErrorMessage"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### hints_common.prebattle.newbie.schemas.attrgetter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

attrgetter(attr, ...) --> attrgetter object

Return a callable object that fetches the given attribute(s) from its operand.
After f = attrgetter('name'), the call f(r) returns r.name.
After g = attrgetter('name', 'date'), the call g(r) returns (r.name, r.date).
After h = attrgetter('name.first', 'name.last'), the call h(r) returns
(r.name.first, r.name.last).

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### hints_common.prebattle.newbie.schemas.hintSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "hints_common.prebattle.newbie.schemas.NewbieHintSchema"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- hints_common.prebattle.newbie.schemas - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- hints_common.prebattle.newbie.schemas.NewbieHintModel - **INHERITS** -> hints_common.prebattle.schemas.BaseHintModel (Runtime class __bases__)
- hints_common.prebattle.newbie.schemas.NewbieHintModel - **DECLARES_METHOD** -> hints_common.prebattle.newbie.schemas.NewbieHintModel._reprArgs (Runtime class dictionary)
- hints_common.prebattle.newbie.schemas.NewbieHintModel - **DECLARES_METHOD** -> hints_common.prebattle.newbie.schemas.NewbieHintModel.isEnabledFor (Runtime class dictionary)
- hints_common.prebattle.newbie.schemas.ValidationError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- hints_common.prebattle.newbie.schemas.NewbiePrebattleHintsConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- hints_common.prebattle.newbie.schemas.NewbiePrebattleHintsConfigModel - **DECLARES_METHOD** -> hints_common.prebattle.newbie.schemas.NewbiePrebattleHintsConfigModel._reprArgs (Runtime class dictionary)
- hints_common.prebattle.newbie.schemas - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- hints_common.prebattle.newbie.schemas.GameParamsSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- hints_common.prebattle.newbie.schemas.GameParamsSchema - **DECLARES_METHOD** -> hints_common.prebattle.newbie.schemas.GameParamsSchema.getModel (Runtime class dictionary)
- hints_common.prebattle.newbie.schemas.GameParamsSchema - **DECLARES_PROPERTY** -> hints_common.prebattle.newbie.schemas.GameParamsSchema.gpKey (Runtime property descriptor)
- hints_common.prebattle.newbie.schemas.ValidationErrorMessage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- hints_common.prebattle.newbie.schemas.ValidationErrorMessage - **DECLARES_PROPERTY** -> hints_common.prebattle.newbie.schemas.ValidationErrorMessage.data (Runtime property descriptor)
- hints_common.prebattle.newbie.schemas - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- hints_common.prebattle.newbie.schemas.attrgetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- hints_common.prebattle.newbie.schemas - **EXPOSES_RUNTIME_INSTANCE** -> hints_common.prebattle.newbie.schemas.NewbieHintSchema (Instance found in module global namespace)
- hints_common.prebattle.newbie.schemas - **IMPORTS** -> typing (Runtime module namespace reference)
- hints_common.prebattle.newbie.schemas.NewbieHintSchema - **INHERITS** -> hints_common.prebattle.schemas.BaseHintSchema (Runtime class __bases__)
- hints_common.prebattle.newbie.schemas.NewbieHintSchema - **DECLARES_METHOD** -> hints_common.prebattle.newbie.schemas.NewbieHintSchema.validateRegistered (Runtime class dictionary)
- hints_common.prebattle.newbie.schemas.BaseHintModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- hints_common.prebattle.newbie.schemas.BaseHintModel - **DECLARES_METHOD** -> hints_common.prebattle.newbie.schemas.BaseHintModel._reprArgs (Runtime class dictionary)
- hints_common.prebattle.newbie.schemas.BaseHintModel - **DECLARES_METHOD** -> hints_common.prebattle.newbie.schemas.BaseHintModel.splitViewClass (Runtime class dictionary)
- hints_common.prebattle.newbie.schemas.BaseHintModel - **DECLARES_METHOD** -> hints_common.prebattle.newbie.schemas.BaseHintModel.isEnabledFor (Runtime class dictionary)
- hints_common.prebattle.newbie.schemas.BaseHintSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- hints_common.prebattle.newbie.schemas.BaseHintSchema - **DECLARES_METHOD** -> hints_common.prebattle.newbie.schemas.BaseHintSchema.validateRegistered (Runtime class dictionary)