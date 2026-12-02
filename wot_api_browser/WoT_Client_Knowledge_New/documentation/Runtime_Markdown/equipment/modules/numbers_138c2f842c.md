# numbers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/numbers
- **Objects:** 21
- **Updated:** 2026-12-02 11:22:08

## Objects

### numbers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/numbers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ABCMeta", 
    "Complex", 
    "Integral", 
    "Number", 
    "Rational", 
    "Real", 
    "abstractmethod", 
    "abstractproperty", 
    "division"
  ]
}

### numbers.ABCMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_invalidation_counter", 
    "_dump_registry", 
    "register"
  ], 
  "bases": [
    "__builtin__.type"
  ]
}

### numbers.ABCMeta._dump_registry

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "numbers.ABCMeta"
}

**Additional Topics:** Platform and System Integration

### numbers.ABCMeta.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subclass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "numbers.ABCMeta"
}

### numbers.Complex

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "conjugate", 
    "imag", 
    "real"
  ], 
  "bases": [
    "numbers.Number"
  ]
}

### numbers.Complex.conjugate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "numbers.Complex"
}

### numbers.Complex.imag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "numbers.Complex"
}

### numbers.Complex.real

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "numbers.Complex"
}

### numbers.Integral

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "denominator", 
    "numerator"
  ], 
  "bases": [
    "numbers.Rational"
  ]
}

### numbers.Integral.denominator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "numbers.Integral"
}

### numbers.Integral.numerator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "numbers.Integral"
}

### numbers.Number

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
    "__builtin__.object"
  ]
}

### numbers.Rational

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
    "denominator", 
    "numerator"
  ], 
  "bases": [
    "numbers.Real"
  ]
}

### numbers.Rational.denominator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "numbers.Rational"
}

### numbers.Rational.numerator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "numbers.Rational"
}

### numbers.Real

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "conjugate", 
    "imag", 
    "real"
  ], 
  "bases": [
    "numbers.Complex"
  ]
}

### numbers.Real.conjugate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "numbers.Real"
}

### numbers.Real.imag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "numbers.Real"
}

### numbers.Real.real

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "numbers.Real"
}

### numbers.abstractmethod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (funcobj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### numbers.abstractproperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

## Relationships

- numbers.Real - **INHERITS** -> numbers.Complex (Runtime class __bases__)
- numbers.Real - **DECLARES_PROPERTY** -> numbers.Real.real (Runtime property descriptor)
- numbers.Real - **DECLARES_PROPERTY** -> numbers.Real.imag (Runtime property descriptor)
- numbers.Real - **DECLARES_METHOD** -> numbers.Real.conjugate (Runtime class dictionary)
- numbers.Integral - **INHERITS** -> numbers.Rational (Runtime class __bases__)
- numbers.Integral - **DECLARES_PROPERTY** -> numbers.Integral.denominator (Runtime property descriptor)
- numbers.Integral - **DECLARES_PROPERTY** -> numbers.Integral.numerator (Runtime property descriptor)
- numbers.Number - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- numbers.ABCMeta - **INHERITS** -> __builtin__.type (Runtime class __bases__)
- numbers.ABCMeta - **DECLARES_METHOD** -> numbers.ABCMeta._dump_registry (Runtime class dictionary)
- numbers.ABCMeta - **DECLARES_METHOD** -> numbers.ABCMeta.register (Runtime class dictionary)
- numbers.abstractproperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- numbers.Complex - **INHERITS** -> numbers.Number (Runtime class __bases__)
- numbers.Complex - **DECLARES_PROPERTY** -> numbers.Complex.real (Runtime property descriptor)
- numbers.Complex - **DECLARES_PROPERTY** -> numbers.Complex.imag (Runtime property descriptor)
- numbers.Complex - **DECLARES_METHOD** -> numbers.Complex.conjugate (Runtime class dictionary)
- numbers.Rational - **INHERITS** -> numbers.Real (Runtime class __bases__)
- numbers.Rational - **DECLARES_PROPERTY** -> numbers.Rational.denominator (Runtime property descriptor)
- numbers.Rational - **DECLARES_PROPERTY** -> numbers.Rational.numerator (Runtime property descriptor)