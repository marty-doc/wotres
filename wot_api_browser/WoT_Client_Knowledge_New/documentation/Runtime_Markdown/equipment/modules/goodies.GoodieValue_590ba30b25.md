# goodies.GoodieValue

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/goodies.GoodieValue
- **Objects:** 13
- **Updated:** 2026-12-02 11:00:06

## Objects

### goodies.GoodieValue

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/goodies/GoodieValue.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "GoodieValue", 
    "GoodieValueType", 
    "SoftException", 
    "TypeVar", 
    "absolute_import", 
    "division", 
    "floor", 
    "round_py2_style_int"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.GoodieValue.GoodieValue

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

**Additional Topics:** Store and Purchases

### goodies.GoodieValue.GoodieValue.absolute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieValue.GoodieValue"
}

**Additional Topics:** Store and Purchases

### goodies.GoodieValue.GoodieValue.delta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieValue.GoodieValue"
}

**Additional Topics:** Store and Purchases

### goodies.GoodieValue.GoodieValue.increase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieValue.GoodieValue"
}

**Additional Topics:** Store and Purchases

### goodies.GoodieValue.GoodieValue.percent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieValue.GoodieValue"
}

**Additional Topics:** Store and Purchases

### goodies.GoodieValue.GoodieValue.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieValue.GoodieValue"
}

**Additional Topics:** Store and Purchases

### goodies.GoodieValue.GoodieValueType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### goodies.GoodieValue.SoftException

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

**Additional Topics:** Logging and Diagnostics, Store and Purchases

### goodies.GoodieValue.TypeVar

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

### goodies.GoodieValue.TypeVar._get_type_vars

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tvars)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.GoodieValue.TypeVar"
}

**Additional Topics:** Store and Purchases

### goodies.GoodieValue.floor

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

floor(x)

Return the floor of x as a float.
This is the largest integral value <= x.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### goodies.GoodieValue.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Store and Purchases

## Relationships

- goodies.GoodieValue.TypeVar - **INHERITS** -> typing._TypingBase (Runtime class __bases__)
- goodies.GoodieValue.TypeVar - **DECLARES_METHOD** -> goodies.GoodieValue.TypeVar._get_type_vars (Runtime class dictionary)
- goodies.GoodieValue.GoodieValue - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- goodies.GoodieValue.GoodieValue - **DECLARES_METHOD** -> goodies.GoodieValue.GoodieValue.percent (Runtime class dictionary)
- goodies.GoodieValue.GoodieValue - **DECLARES_METHOD** -> goodies.GoodieValue.GoodieValue.delta (Runtime class dictionary)
- goodies.GoodieValue.GoodieValue - **DECLARES_METHOD** -> goodies.GoodieValue.GoodieValue.reduce (Runtime class dictionary)
- goodies.GoodieValue.GoodieValue - **DECLARES_METHOD** -> goodies.GoodieValue.GoodieValue.increase (Runtime class dictionary)
- goodies.GoodieValue.GoodieValue - **DECLARES_METHOD** -> goodies.GoodieValue.GoodieValue.absolute (Runtime class dictionary)
- goodies.GoodieValue.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)