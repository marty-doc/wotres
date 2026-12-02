# frameworks.wulf.formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frameworks.wulf.formatters
- **Objects:** 20
- **Updated:** 2026-12-02 10:58:58

## Objects

### frameworks.wulf.formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/frameworks/wulf/formatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DateFormatType", 
    "Formatters", 
    "NumberFormatType", 
    "PyObjectEntity", 
    "RealFormatType", 
    "TimeFormatType", 
    "absolute_import", 
    "typing"
  ]
}

### frameworks.wulf.formatters.DateFormatType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LONG_FORMAT", 
    "SHORT_FORMAT", 
    "YEAR_MONTH"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.formatters.Formatters

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "caseMap", 
    "create", 
    "destroy", 
    "getDateFormat", 
    "getNumberFormat", 
    "getRealFormat", 
    "getTimeFormat"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### frameworks.wulf.formatters.Formatters.caseMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, caseType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.formatters.Formatters"
}

### frameworks.wulf.formatters.Formatters.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.formatters.Formatters"
}

### frameworks.wulf.formatters.Formatters.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.formatters.Formatters"
}

**Additional Topics:** Damage and Destruction

### frameworks.wulf.formatters.Formatters.getDateFormat

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.formatters.Formatters"
}

### frameworks.wulf.formatters.Formatters.getNumberFormat

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.formatters.Formatters"
}

### frameworks.wulf.formatters.Formatters.getRealFormat

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.formatters.Formatters"
}

### frameworks.wulf.formatters.Formatters.getTimeFormat

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.formatters.Formatters"
}

### frameworks.wulf.formatters.NumberFormatType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GOLD", 
    "INTEGRAL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.formatters.PyObjectEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_PyObjectEntity__cppObject", 
    "_bind", 
    "_unbind", 
    "bind", 
    "isBound", 
    "proxy", 
    "unbind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components

### frameworks.wulf.formatters.PyObjectEntity._bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.formatters.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### frameworks.wulf.formatters.PyObjectEntity._unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.formatters.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### frameworks.wulf.formatters.PyObjectEntity.bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.formatters.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### frameworks.wulf.formatters.PyObjectEntity.isBound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.formatters.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### frameworks.wulf.formatters.PyObjectEntity.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.formatters.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### frameworks.wulf.formatters.PyObjectEntity.unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.formatters.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### frameworks.wulf.formatters.RealFormatType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "FRACTIONAL", 
    "WO_ZERO_DIGITS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.formatters.TimeFormatType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LONG_FORMAT", 
    "SHORT_FORMAT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Relationships

- frameworks.wulf.formatters.RealFormatType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.formatters.PyObjectEntity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks.wulf.formatters.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.formatters.PyObjectEntity.unbind (Runtime class dictionary)
- frameworks.wulf.formatters.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.formatters.PyObjectEntity.isBound (Runtime class dictionary)
- frameworks.wulf.formatters.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.formatters.PyObjectEntity.bind (Runtime class dictionary)
- frameworks.wulf.formatters.PyObjectEntity - **DECLARES_PROPERTY** -> frameworks.wulf.formatters.PyObjectEntity.proxy (Runtime property descriptor)
- frameworks.wulf.formatters.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.formatters.PyObjectEntity._bind (Runtime class dictionary)
- frameworks.wulf.formatters.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.formatters.PyObjectEntity._unbind (Runtime class dictionary)
- frameworks.wulf.formatters.TimeFormatType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.formatters.Formatters - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.formatters.Formatters - **DECLARES_METHOD** -> frameworks.wulf.formatters.Formatters.caseMap (Runtime class dictionary)
- frameworks.wulf.formatters.Formatters - **DECLARES_METHOD** -> frameworks.wulf.formatters.Formatters.getRealFormat (Runtime class dictionary)
- frameworks.wulf.formatters.Formatters - **DECLARES_METHOD** -> frameworks.wulf.formatters.Formatters.create (Runtime class dictionary)
- frameworks.wulf.formatters.Formatters - **DECLARES_METHOD** -> frameworks.wulf.formatters.Formatters.getNumberFormat (Runtime class dictionary)
- frameworks.wulf.formatters.Formatters - **DECLARES_METHOD** -> frameworks.wulf.formatters.Formatters.getTimeFormat (Runtime class dictionary)
- frameworks.wulf.formatters.Formatters - **DECLARES_METHOD** -> frameworks.wulf.formatters.Formatters.getDateFormat (Runtime class dictionary)
- frameworks.wulf.formatters.Formatters - **DECLARES_METHOD** -> frameworks.wulf.formatters.Formatters.destroy (Runtime class dictionary)
- frameworks.wulf.formatters - **IMPORTS** -> typing (Runtime module namespace reference)
- frameworks.wulf.formatters.NumberFormatType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.formatters.DateFormatType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)