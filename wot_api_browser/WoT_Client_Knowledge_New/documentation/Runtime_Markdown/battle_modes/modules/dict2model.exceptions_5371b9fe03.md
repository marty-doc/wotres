# dict2model.exceptions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/dict2model.exceptions
- **Objects:** 7
- **Updated:** 2026-12-02 10:58:50

## Objects

### dict2model.exceptions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dict2model/exceptions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AccessToFieldDeniedError", 
    "CumulativeIterableValidationError", 
    "SoftException", 
    "ValidationError", 
    "ValidationErrorMessage", 
    "absolute_import", 
    "pprint", 
    "typing", 
    "utils"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### dict2model.exceptions.AccessToFieldDeniedError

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### dict2model.exceptions.CumulativeIterableValidationError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "dict2model.exceptions.ValidationError"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Security and Validation

### dict2model.exceptions.SoftException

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

### dict2model.exceptions.ValidationError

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Security and Validation

### dict2model.exceptions.ValidationErrorMessage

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Security and Validation

### dict2model.exceptions.ValidationErrorMessage.data

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dict2model.exceptions.ValidationErrorMessage"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Security and Validation

## Relationships

- dict2model.exceptions.AccessToFieldDeniedError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- dict2model.exceptions.ValidationError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- dict2model.exceptions - **IMPORTS** -> dict2model.utils (Runtime module namespace reference)
- dict2model.exceptions - **IMPORTS** -> pprint (Runtime module namespace reference)
- dict2model.exceptions.ValidationErrorMessage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dict2model.exceptions.ValidationErrorMessage - **DECLARES_PROPERTY** -> dict2model.exceptions.ValidationErrorMessage.data (Runtime property descriptor)
- dict2model.exceptions - **IMPORTS** -> typing (Runtime module namespace reference)
- dict2model.exceptions.CumulativeIterableValidationError - **INHERITS** -> dict2model.exceptions.ValidationError (Runtime class __bases__)
- dict2model.exceptions.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)