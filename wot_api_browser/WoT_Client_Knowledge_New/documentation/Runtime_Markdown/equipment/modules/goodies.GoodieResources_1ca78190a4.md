# goodies.GoodieResources

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/goodies.GoodieResources
- **Objects:** 21
- **Updated:** 2026-12-02 11:00:05

## Objects

### goodies.GoodieResources

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/goodies/GoodieResources.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "Credits", 
    "CrewExperience", 
    "Experience", 
    "FreeExperience", 
    "FrontlineExperience", 
    "Gold", 
    "GoodieResource", 
    "GoodieResourceType", 
    "GoodieValue", 
    "TYPE_CHECKING", 
    "TypeVar", 
    "absolute_import"
  ]
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.GoodieResources.Credits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

**Additional Topics:** Resources and Configuration, Progression and Economy, Store and Purchases

### goodies.GoodieResources.CrewExperience

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

**Additional Topics:** Resources and Configuration, Crew and Skills, Progression and Economy, Store and Purchases

### goodies.GoodieResources.Experience

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

**Additional Topics:** Resources and Configuration, Progression and Economy, Store and Purchases

### goodies.GoodieResources.FreeExperience

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

**Additional Topics:** Resources and Configuration, Progression and Economy, Store and Purchases

### goodies.GoodieResources.FrontlineExperience

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

**Additional Topics:** Resources and Configuration, Progression and Economy, Store and Purchases

### goodies.GoodieResources.Gold

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.GoodieResources.GoodieResource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_value", 
    "iterate", 
    "provideCompatibleValueDescr", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.GoodieResources.GoodieResource.iterate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieResources.GoodieResource"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.GoodieResources.GoodieResource.provideCompatibleValueDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, actualVal, isPercent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieResources.GoodieResource"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.GoodieResources.GoodieResource.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.GoodieResources.GoodieResource"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.GoodieResources.GoodieResourceType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.GoodieResources.GoodieValue

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "absolute", 
    "delta", 
    "increase", 
    "isAbsolute", 
    "percent", 
    "reduce", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.GoodieResources.GoodieValue.absolute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieResources.GoodieValue"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.GoodieResources.GoodieValue.delta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieResources.GoodieValue"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.GoodieResources.GoodieValue.increase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieResources.GoodieValue"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.GoodieResources.GoodieValue.percent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieResources.GoodieValue"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.GoodieResources.GoodieValue.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieResources.GoodieValue"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.GoodieResources.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.GoodieResources.TypeVar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_get_type_vars"
  ], 
  "bases": [
    "typing._TypingBase"
  ]
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.GoodieResources.TypeVar._get_type_vars

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tvars)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieResources.TypeVar"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

## Relationships

- goodies.GoodieResources.FrontlineExperience - **INHERITS** -> goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.GoodieResources.CrewExperience - **INHERITS** -> goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.GoodieResources.TypeVar - **INHERITS** -> typing._TypingBase (Runtime class __bases__)
- goodies.GoodieResources.TypeVar - **DECLARES_METHOD** -> goodies.GoodieResources.TypeVar._get_type_vars (Runtime class dictionary)
- goodies.GoodieResources.Gold - **INHERITS** -> goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.GoodieResources.GoodieResource - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- goodies.GoodieResources.GoodieResource - **DECLARES_METHOD** -> goodies.GoodieResources.GoodieResource.provideCompatibleValueDescr (Runtime class dictionary)
- goodies.GoodieResources.GoodieResource - **DECLARES_PROPERTY** -> goodies.GoodieResources.GoodieResource.value (Runtime property descriptor)
- goodies.GoodieResources.GoodieResource - **DECLARES_METHOD** -> goodies.GoodieResources.GoodieResource.iterate (Runtime class dictionary)
- goodies.GoodieResources.FreeExperience - **INHERITS** -> goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.GoodieResources.Experience - **INHERITS** -> goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.GoodieResources.Credits - **INHERITS** -> goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.GoodieResources.GoodieValue - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- goodies.GoodieResources.GoodieValue - **DECLARES_METHOD** -> goodies.GoodieResources.GoodieValue.percent (Runtime class dictionary)
- goodies.GoodieResources.GoodieValue - **DECLARES_METHOD** -> goodies.GoodieResources.GoodieValue.delta (Runtime class dictionary)
- goodies.GoodieResources.GoodieValue - **DECLARES_METHOD** -> goodies.GoodieResources.GoodieValue.reduce (Runtime class dictionary)
- goodies.GoodieResources.GoodieValue - **DECLARES_METHOD** -> goodies.GoodieResources.GoodieValue.increase (Runtime class dictionary)
- goodies.GoodieResources.GoodieValue - **DECLARES_METHOD** -> goodies.GoodieResources.GoodieValue.absolute (Runtime class dictionary)