# dict2model.types

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/dict2model.types
- **Objects:** 13
- **Updated:** 2026-12-02 10:58:51

## Objects

### dict2model.types

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dict2model/types.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "Model", 
    "SchemaModelClassesType", 
    "TFilter", 
    "TFilterParams", 
    "Validator", 
    "ValidatorType", 
    "ValidatorsType", 
    "_ModelClassType", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.types.Model

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_reprArgs", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.types.Model._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.types.Model"
}

**Additional Topics:** Equipment and Consumables

### dict2model.types.Model.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.types.Model"
}

**Additional Topics:** Equipment and Consumables

### dict2model.types.SchemaModelClassesType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### dict2model.types.TFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Callable", 
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.types.TFilter._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.types.TFilter"
}

**Additional Topics:** Equipment and Consumables

### dict2model.types.TFilterParams

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### dict2model.types.Validator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_reprArgs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.types.Validator._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.types.Validator"
}

**Additional Topics:** Equipment and Consumables

### dict2model.types.ValidatorType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### dict2model.types.ValidatorsType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### dict2model.types._ModelClassType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- dict2model.types.TFilter - **INHERITS** -> typing.Callable (Runtime class __bases__)
- dict2model.types.TFilter - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- dict2model.types.TFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dict2model.types.TFilter - **DECLARES_METHOD** -> dict2model.types.TFilter._gorg (Runtime class dictionary)
- dict2model.types.Validator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dict2model.types.Validator - **DECLARES_METHOD** -> dict2model.types.Validator._reprArgs (Runtime class dictionary)
- dict2model.types - **IMPORTS** -> typing (Runtime module namespace reference)
- dict2model.types.Model - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dict2model.types.Model - **DECLARES_METHOD** -> dict2model.types.Model._reprArgs (Runtime class dictionary)
- dict2model.types.Model - **DECLARES_METHOD** -> dict2model.types.Model.toDict (Runtime class dictionary)