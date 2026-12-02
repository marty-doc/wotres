# goodies.goodie_multiple_resources

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/goodies.goodie_multiple_resources
- **Objects:** 22
- **Updated:** 2026-12-02 11:00:06

## Objects

### goodies.goodie_multiple_resources

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/goodies/goodie_multiple_resources.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "FreeXpCrewXpMultiResourceList", 
    "FreeXpMainXpMultiResourceList", 
    "GoodieMultiResourceList", 
    "GoodieMultiValueDescr", 
    "GoodieValue", 
    "MultiValueResourceObject", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "res"
  ]
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.goodie_multiple_resources.FreeXpCrewXpMultiResourceList

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getSupportedResourceSubTypes"
  ], 
  "bases": [
    "goodies.goodie_multiple_resources.GoodieMultiResourceList"
  ]
}

**Additional Topics:** Resources and Configuration, Crew and Skills, Store and Purchases

### goodies.goodie_multiple_resources.FreeXpCrewXpMultiResourceList._getSupportedResourceSubTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_multiple_resources.FreeXpCrewXpMultiResourceList"
}

**Additional Topics:** Resources and Configuration, Crew and Skills, Store and Purchases

### goodies.goodie_multiple_resources.FreeXpMainXpMultiResourceList

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getSupportedResourceSubTypes"
  ], 
  "bases": [
    "goodies.goodie_multiple_resources.GoodieMultiResourceList"
  ]
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.goodie_multiple_resources.FreeXpMainXpMultiResourceList._getSupportedResourceSubTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_multiple_resources.FreeXpMainXpMultiResourceList"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.goodie_multiple_resources.GoodieMultiResourceList

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getSupportedResourceSubTypes", 
    "_subResources", 
    "iterate", 
    "provideCompatibleValueDescr"
  ], 
  "bases": [
    "goodies.GoodieResources.GoodieResource"
  ]
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.goodie_multiple_resources.GoodieMultiResourceList._getSupportedResourceSubTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_multiple_resources.GoodieMultiResourceList"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.goodie_multiple_resources.GoodieMultiResourceList.iterate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_multiple_resources.GoodieMultiResourceList"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.goodie_multiple_resources.GoodieMultiResourceList.provideCompatibleValueDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, actualVal, isPercent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_multiple_resources.GoodieMultiResourceList"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.goodie_multiple_resources.GoodieMultiValueDescr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "delta", 
    "increase", 
    "reduce"
  ], 
  "bases": [
    "goodies.GoodieValue.GoodieValue"
  ]
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.goodie_multiple_resources.GoodieMultiValueDescr.delta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_multiple_resources.GoodieMultiValueDescr"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.goodie_multiple_resources.GoodieMultiValueDescr.increase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_multiple_resources.GoodieMultiValueDescr"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.goodie_multiple_resources.GoodieMultiValueDescr.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_multiple_resources.GoodieMultiValueDescr"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.goodie_multiple_resources.GoodieValue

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

### goodies.goodie_multiple_resources.GoodieValue.absolute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_multiple_resources.GoodieValue"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.goodie_multiple_resources.GoodieValue.delta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_multiple_resources.GoodieValue"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.goodie_multiple_resources.GoodieValue.increase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_multiple_resources.GoodieValue"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.goodie_multiple_resources.GoodieValue.percent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_multiple_resources.GoodieValue"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.goodie_multiple_resources.GoodieValue.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.goodie_multiple_resources.GoodieValue"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.goodie_multiple_resources.MultiValueResourceObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_MultiValueResourceObject__values", 
    "values"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.goodie_multiple_resources.MultiValueResourceObject.values

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.goodie_multiple_resources.MultiValueResourceObject"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.goodie_multiple_resources.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

## Relationships

- goodies.goodie_multiple_resources.GoodieValue - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- goodies.goodie_multiple_resources.GoodieValue - **DECLARES_METHOD** -> goodies.goodie_multiple_resources.GoodieValue.percent (Runtime class dictionary)
- goodies.goodie_multiple_resources.GoodieValue - **DECLARES_METHOD** -> goodies.goodie_multiple_resources.GoodieValue.delta (Runtime class dictionary)
- goodies.goodie_multiple_resources.GoodieValue - **DECLARES_METHOD** -> goodies.goodie_multiple_resources.GoodieValue.reduce (Runtime class dictionary)
- goodies.goodie_multiple_resources.GoodieValue - **DECLARES_METHOD** -> goodies.goodie_multiple_resources.GoodieValue.increase (Runtime class dictionary)
- goodies.goodie_multiple_resources.GoodieValue - **DECLARES_METHOD** -> goodies.goodie_multiple_resources.GoodieValue.absolute (Runtime class dictionary)
- goodies.goodie_multiple_resources - **IMPORTS** -> goodies.GoodieResources (Runtime module namespace reference)
- goodies.goodie_multiple_resources.FreeXpCrewXpMultiResourceList - **INHERITS** -> goodies.goodie_multiple_resources.GoodieMultiResourceList (Runtime class __bases__)
- goodies.goodie_multiple_resources.FreeXpCrewXpMultiResourceList - **DECLARES_METHOD** -> goodies.goodie_multiple_resources.FreeXpCrewXpMultiResourceList._getSupportedResourceSubTypes (Runtime class dictionary)
- goodies.goodie_multiple_resources.GoodieMultiValueDescr - **INHERITS** -> goodies.GoodieValue.GoodieValue (Runtime class __bases__)
- goodies.goodie_multiple_resources.GoodieMultiValueDescr - **DECLARES_METHOD** -> goodies.goodie_multiple_resources.GoodieMultiValueDescr.increase (Runtime class dictionary)
- goodies.goodie_multiple_resources.GoodieMultiValueDescr - **DECLARES_METHOD** -> goodies.goodie_multiple_resources.GoodieMultiValueDescr.delta (Runtime class dictionary)
- goodies.goodie_multiple_resources.GoodieMultiValueDescr - **DECLARES_METHOD** -> goodies.goodie_multiple_resources.GoodieMultiValueDescr.reduce (Runtime class dictionary)
- goodies.goodie_multiple_resources.FreeXpMainXpMultiResourceList - **INHERITS** -> goodies.goodie_multiple_resources.GoodieMultiResourceList (Runtime class __bases__)
- goodies.goodie_multiple_resources.FreeXpMainXpMultiResourceList - **DECLARES_METHOD** -> goodies.goodie_multiple_resources.FreeXpMainXpMultiResourceList._getSupportedResourceSubTypes (Runtime class dictionary)
- goodies.goodie_multiple_resources.GoodieMultiResourceList - **INHERITS** -> goodies.GoodieResources.GoodieResource (Runtime class __bases__)
- goodies.goodie_multiple_resources.GoodieMultiResourceList - **DECLARES_METHOD** -> goodies.goodie_multiple_resources.GoodieMultiResourceList.provideCompatibleValueDescr (Runtime class dictionary)
- goodies.goodie_multiple_resources.GoodieMultiResourceList - **DECLARES_METHOD** -> goodies.goodie_multiple_resources.GoodieMultiResourceList.iterate (Runtime class dictionary)
- goodies.goodie_multiple_resources.GoodieMultiResourceList - **DECLARES_METHOD** -> goodies.goodie_multiple_resources.GoodieMultiResourceList._getSupportedResourceSubTypes (Runtime class dictionary)
- goodies.goodie_multiple_resources.MultiValueResourceObject - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- goodies.goodie_multiple_resources.MultiValueResourceObject - **DECLARES_PROPERTY** -> goodies.goodie_multiple_resources.MultiValueResourceObject.values (Runtime property descriptor)