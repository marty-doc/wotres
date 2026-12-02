# dict2model.schemas

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/dict2model.schemas
- **Objects:** 17
- **Updated:** 2026-12-02 10:58:51

## Objects

### dict2model.schemas

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dict2model/schemas.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AccessDeniedField", 
    "Model", 
    "Schema", 
    "SchemaModelType", 
    "SoftException", 
    "ValidationError", 
    "ValidationErrorMessage", 
    "_logger", 
    "absolute_import", 
    "accessDeniedField", 
    "logging", 
    "patched_typing", 
    "traceback", 
    "typing", 
    "validate", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.schemas.AccessDeniedField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### dict2model.schemas.Model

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

### dict2model.schemas.Model._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.schemas.Model"
}

**Additional Topics:** Equipment and Consumables

### dict2model.schemas.Model.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.schemas.Model"
}

**Additional Topics:** Equipment and Consumables

### dict2model.schemas.Schema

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

### dict2model.schemas.Schema._deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.schemas.Schema"
}

**Additional Topics:** Equipment and Consumables

### dict2model.schemas.Schema._serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.schemas.Schema"
}

**Additional Topics:** Equipment and Consumables

### dict2model.schemas.Schema.deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.schemas.Schema"
}

**Additional Topics:** Equipment and Consumables

### dict2model.schemas.Schema.serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.schemas.Schema"
}

**Additional Topics:** Equipment and Consumables

### dict2model.schemas.SchemaModelType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### dict2model.schemas.SoftException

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

### dict2model.schemas.ValidationError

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

### dict2model.schemas.ValidationErrorMessage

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

### dict2model.schemas.ValidationErrorMessage.data

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dict2model.schemas.ValidationErrorMessage"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.schemas._logger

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

### dict2model.schemas.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- dict2model.schemas.AccessDeniedField - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dict2model.schemas.Schema - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- dict2model.schemas.Schema - **DECLARES_METHOD** -> dict2model.schemas.Schema.deserialize (Runtime class dictionary)
- dict2model.schemas.Schema - **DECLARES_METHOD** -> dict2model.schemas.Schema.serialize (Runtime class dictionary)
- dict2model.schemas.Schema - **DECLARES_METHOD** -> dict2model.schemas.Schema._deserialize (Runtime class dictionary)
- dict2model.schemas.Schema - **DECLARES_METHOD** -> dict2model.schemas.Schema._serialize (Runtime class dictionary)
- dict2model.schemas - **IMPORTS** -> logging (Runtime module namespace reference)
- dict2model.schemas.ValidationError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- dict2model.schemas - **IMPORTS** -> traceback (Runtime module namespace reference)
- dict2model.schemas.ValidationErrorMessage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dict2model.schemas.ValidationErrorMessage - **DECLARES_PROPERTY** -> dict2model.schemas.ValidationErrorMessage.data (Runtime property descriptor)
- dict2model.schemas - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- dict2model.schemas.Model - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dict2model.schemas.Model - **DECLARES_METHOD** -> dict2model.schemas.Model._reprArgs (Runtime class dictionary)
- dict2model.schemas.Model - **DECLARES_METHOD** -> dict2model.schemas.Model.toDict (Runtime class dictionary)
- dict2model.schemas - **IMPORTS** -> typing (Runtime module namespace reference)
- dict2model.schemas - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- dict2model.schemas.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- dict2model.schemas - **IMPORTS** -> py2to3.patched_typing (Runtime module namespace reference)