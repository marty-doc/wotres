# dict2model.validate

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/dict2model.validate
- **Objects:** 36
- **Updated:** 2026-12-02 10:58:51

## Objects

### dict2model.validate

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dict2model/validate.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "CumulativeIterableValidationError", 
    "IterableAnyTrue", 
    "IterableOfSequential", 
    "IterableOfUnique", 
    "IterableValidator", 
    "Length", 
    "NoneOf", 
    "OneOf", 
    "Range", 
    "Regexp", 
    "SoftException", 
    "URL", 
    "ValidateIterable", 
    "ValidationError", 
    "ValidationErrorMessage", 
    "Validator", 
    "_IterableAttrValidator", 
    "absolute_import", 
    "prepareValidators", 
    "re", 
    "runValidators", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.CumulativeIterableValidationError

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

**Additional Topics:** Security and Validation, Equipment and Consumables

### dict2model.validate.IterableAnyTrue

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "createStorage"
  ], 
  "bases": [
    "dict2model.validate._IterableAttrValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.IterableAnyTrue.createStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.validate.IterableAnyTrue"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.IterableOfSequential

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_firstValue", 
    "createStorage"
  ], 
  "bases": [
    "dict2model.validate._IterableAttrValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.IterableOfSequential.createStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.validate.IterableOfSequential"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.IterableOfUnique

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "createStorage"
  ], 
  "bases": [
    "dict2model.validate._IterableAttrValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.IterableOfUnique.createStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.validate.IterableOfUnique"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.IterableValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "createStorage"
  ], 
  "bases": [
    "dict2model.validate.Validator"
  ]
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.IterableValidator.createStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.validate.IterableValidator"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.Length

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_equal", 
    "_formatError", 
    "_messageAll", 
    "_messageEqual", 
    "_messageMax", 
    "_messageMin", 
    "_reprArgs"
  ], 
  "bases": [
    "dict2model.validate.Range"
  ]
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.Length._formatError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.validate.Length"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.Length._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.validate.Length"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.NoneOf

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_choices", 
    "_choicesText", 
    "_message", 
    "_reprArgs"
  ], 
  "bases": [
    "dict2model.validate.Validator"
  ]
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.NoneOf._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.validate.NoneOf"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.OneOf

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_message"
  ], 
  "bases": [
    "dict2model.validate.NoneOf"
  ]
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.Range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_formatError", 
    "_max", 
    "_messageAll", 
    "_messageMax", 
    "_messageMin", 
    "_min", 
    "_reprArgs"
  ], 
  "bases": [
    "dict2model.validate.Validator"
  ]
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.Range._formatError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.validate.Range"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.Range._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.validate.Range"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.Regexp

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_message", 
    "_regex", 
    "_reprArgs"
  ], 
  "bases": [
    "dict2model.validate.Validator"
  ]
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.Regexp._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.validate.Regexp"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.SoftException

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Security and Validation

### dict2model.validate.URL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "RegexMemoizer", 
    "_message", 
    "_regex", 
    "_reprArgs", 
    "_schemes", 
    "relative", 
    "requireTld"
  ], 
  "bases": [
    "dict2model.validate.Validator"
  ]
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.URL.RegexMemoizer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.validate.URL"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.URL._regex

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.validate.URL"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.URL._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.validate.URL"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.ValidateIterable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_storageCreator", 
    "_validators"
  ], 
  "bases": [
    "dict2model.validate.Validator"
  ]
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.ValidationError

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

**Additional Topics:** Security and Validation, Equipment and Consumables

### dict2model.validate.ValidationErrorMessage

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

**Additional Topics:** Security and Validation, Equipment and Consumables

### dict2model.validate.ValidationErrorMessage.data

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dict2model.validate.ValidationErrorMessage"
}

**Additional Topics:** Security and Validation, Equipment and Consumables

### dict2model.validate.Validator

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

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.Validator._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.validate.Validator"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate._IterableAttrValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_attrName", 
    "getValue"
  ], 
  "bases": [
    "dict2model.validate.IterableValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate._IterableAttrValidator.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dict2model.validate._IterableAttrValidator"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.prepareValidators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (validators)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### dict2model.validate.runValidators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (validations, toValidate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Security and Validation

## Relationships

- dict2model.validate.OneOf - **INHERITS** -> dict2model.validate.NoneOf (Runtime class __bases__)
- dict2model.validate.Regexp - **INHERITS** -> dict2model.validate.Validator (Runtime class __bases__)
- dict2model.validate.Regexp - **DECLARES_METHOD** -> dict2model.validate.Regexp._reprArgs (Runtime class dictionary)
- dict2model.validate.ValidationError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- dict2model.validate - **IMPORTS** -> typing (Runtime module namespace reference)
- dict2model.validate.IterableOfSequential - **INHERITS** -> dict2model.validate._IterableAttrValidator (Runtime class __bases__)
- dict2model.validate.IterableOfSequential - **DECLARES_METHOD** -> dict2model.validate.IterableOfSequential.createStorage (Runtime class dictionary)
- dict2model.validate.IterableOfUnique - **INHERITS** -> dict2model.validate._IterableAttrValidator (Runtime class __bases__)
- dict2model.validate.IterableOfUnique - **DECLARES_METHOD** -> dict2model.validate.IterableOfUnique.createStorage (Runtime class dictionary)
- dict2model.validate.Length - **INHERITS** -> dict2model.validate.Range (Runtime class __bases__)
- dict2model.validate.Length - **DECLARES_METHOD** -> dict2model.validate.Length._reprArgs (Runtime class dictionary)
- dict2model.validate.Length - **DECLARES_METHOD** -> dict2model.validate.Length._formatError (Runtime class dictionary)
- dict2model.validate.Validator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dict2model.validate.Validator - **DECLARES_METHOD** -> dict2model.validate.Validator._reprArgs (Runtime class dictionary)
- dict2model.validate.CumulativeIterableValidationError - **INHERITS** -> dict2model.exceptions.ValidationError (Runtime class __bases__)
- dict2model.validate.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- dict2model.validate._IterableAttrValidator - **INHERITS** -> dict2model.validate.IterableValidator (Runtime class __bases__)
- dict2model.validate._IterableAttrValidator - **DECLARES_METHOD** -> dict2model.validate._IterableAttrValidator.getValue (Runtime class dictionary)
- dict2model.validate - **IMPORTS** -> re (Runtime module namespace reference)
- dict2model.validate.Range - **INHERITS** -> dict2model.validate.Validator (Runtime class __bases__)
- dict2model.validate.Range - **DECLARES_METHOD** -> dict2model.validate.Range._reprArgs (Runtime class dictionary)
- dict2model.validate.Range - **DECLARES_METHOD** -> dict2model.validate.Range._formatError (Runtime class dictionary)
- dict2model.validate.ValidateIterable - **INHERITS** -> dict2model.validate.Validator (Runtime class __bases__)
- dict2model.validate.URL - **INHERITS** -> dict2model.validate.Validator (Runtime class __bases__)
- dict2model.validate.URL - **DECLARES_METHOD** -> dict2model.validate.URL._reprArgs (Runtime class dictionary)
- dict2model.validate.URL - **DECLARES_METHOD** -> dict2model.validate.URL._regex (Runtime class dictionary)
- dict2model.validate.URL - **DECLARES_METHOD** -> dict2model.validate.URL.RegexMemoizer (Runtime class dictionary)
- dict2model.validate.IterableAnyTrue - **INHERITS** -> dict2model.validate._IterableAttrValidator (Runtime class __bases__)
- dict2model.validate.IterableAnyTrue - **DECLARES_METHOD** -> dict2model.validate.IterableAnyTrue.createStorage (Runtime class dictionary)
- dict2model.validate.NoneOf - **INHERITS** -> dict2model.validate.Validator (Runtime class __bases__)
- dict2model.validate.NoneOf - **DECLARES_METHOD** -> dict2model.validate.NoneOf._reprArgs (Runtime class dictionary)
- dict2model.validate.IterableValidator - **INHERITS** -> dict2model.validate.Validator (Runtime class __bases__)
- dict2model.validate.IterableValidator - **DECLARES_METHOD** -> dict2model.validate.IterableValidator.createStorage (Runtime class dictionary)
- dict2model.validate.ValidationErrorMessage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dict2model.validate.ValidationErrorMessage - **DECLARES_PROPERTY** -> dict2model.validate.ValidationErrorMessage.data (Runtime property descriptor)