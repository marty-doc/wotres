# goodies.GoodieConditions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/goodies.GoodieConditions
- **Objects:** 7
- **Updated:** 2026-12-02 11:00:05

## Objects

### goodies.GoodieConditions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/goodies/GoodieConditions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "Condition", 
    "GoodieConditionType", 
    "MaxVehicleLevel", 
    "TypeVar", 
    "absolute_import"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.GoodieConditions.Condition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.GoodieConditions.Condition.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieConditions.Condition"
}

**Additional Topics:** Store and Purchases

### goodies.GoodieConditions.GoodieConditionType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### goodies.GoodieConditions.MaxVehicleLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "goodies.GoodieConditions.Condition"
  ]
}

**Additional Topics:** Store and Purchases, Vehicles

### goodies.GoodieConditions.TypeVar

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

**Additional Topics:** Store and Purchases

### goodies.GoodieConditions.TypeVar._get_type_vars

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tvars)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieConditions.TypeVar"
}

**Additional Topics:** Store and Purchases

## Relationships

- goodies.GoodieConditions.TypeVar - **INHERITS** -> typing._TypingBase (Runtime class __bases__)
- goodies.GoodieConditions.TypeVar - **DECLARES_METHOD** -> goodies.GoodieConditions.TypeVar._get_type_vars (Runtime class dictionary)
- goodies.GoodieConditions.Condition - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- goodies.GoodieConditions.Condition - **DECLARES_METHOD** -> goodies.GoodieConditions.Condition.check (Runtime class dictionary)
- goodies.GoodieConditions.MaxVehicleLevel - **INHERITS** -> goodies.GoodieConditions.Condition (Runtime class __bases__)