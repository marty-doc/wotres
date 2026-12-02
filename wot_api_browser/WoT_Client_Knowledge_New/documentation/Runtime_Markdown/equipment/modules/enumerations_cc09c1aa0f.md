# enumerations

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/enumerations
- **Objects:** 20
- **Updated:** 2026-12-02 10:58:55

## Objects

### enumerations

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/enumerations.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "AttributeEnumItem", 
    "CallabbleEnumItem", 
    "EnumException", 
    "EnumItem", 
    "Enumeration", 
    "SoftException", 
    "absolute_import", 
    "basestring", 
    "iteritems", 
    "listvalues"
  ]
}

### enumerations.AttributeEnumItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_AttributeEnumItem__data", 
    "get"
  ], 
  "bases": [
    "enumerations.EnumItem"
  ]
}

**Additional Topics:** XML and Game Configuration

### enumerations.AttributeEnumItem.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "enumerations.AttributeEnumItem"
}

**Additional Topics:** XML and Game Configuration

### enumerations.CallabbleEnumItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallabbleEnumItem__function"
  ], 
  "bases": [
    "enumerations.EnumItem"
  ]
}

**Additional Topics:** Client-Server Communication

### enumerations.EnumException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Logging and Diagnostics

### enumerations.EnumItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_EnumItem__index", 
    "_EnumItem__name", 
    "index", 
    "name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### enumerations.EnumItem.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "enumerations.EnumItem"
}

### enumerations.EnumItem.name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "enumerations.EnumItem"
}

### enumerations.Enumeration

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

<member '__doc__' of 'Enumeration' objects>

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_Enumeration__appendEnumItem", 
    "_Enumeration__appendEnumItems", 
    "_Enumeration__idxLookup", 
    "_Enumeration__lookup", 
    "all", 
    "inject", 
    "keys", 
    "lookup", 
    "of"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### enumerations.Enumeration._Enumeration__appendEnumItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, enumItem, instance, uniqueNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "enumerations.Enumeration"
}

### enumerations.Enumeration._Enumeration__appendEnumItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enumList, instance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "enumerations.Enumeration"
}

### enumerations.Enumeration.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "enumerations.Enumeration"
}

### enumerations.Enumeration.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "enumerations.Enumeration"
}

### enumerations.Enumeration.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "enumerations.Enumeration"
}

### enumerations.Enumeration.lookup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "enumerations.Enumeration"
}

### enumerations.Enumeration.of

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "enumerations.Enumeration"
}

### enumerations.SoftException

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

**Additional Topics:** Logging and Diagnostics

### enumerations.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### enumerations.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### enumerations.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- enumerations.EnumItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- enumerations.EnumItem - **DECLARES_METHOD** -> enumerations.EnumItem.index (Runtime class dictionary)
- enumerations.EnumItem - **DECLARES_METHOD** -> enumerations.EnumItem.name (Runtime class dictionary)
- enumerations.EnumException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- enumerations.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- enumerations.CallabbleEnumItem - **INHERITS** -> enumerations.EnumItem (Runtime class __bases__)
- enumerations.Enumeration - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- enumerations.Enumeration - **DECLARES_METHOD** -> enumerations.Enumeration._Enumeration__appendEnumItem (Runtime class dictionary)
- enumerations.Enumeration - **DECLARES_METHOD** -> enumerations.Enumeration._Enumeration__appendEnumItems (Runtime class dictionary)
- enumerations.Enumeration - **DECLARES_METHOD** -> enumerations.Enumeration.keys (Runtime class dictionary)
- enumerations.Enumeration - **DECLARES_METHOD** -> enumerations.Enumeration.of (Runtime class dictionary)
- enumerations.Enumeration - **DECLARES_METHOD** -> enumerations.Enumeration.all (Runtime class dictionary)
- enumerations.Enumeration - **DECLARES_METHOD** -> enumerations.Enumeration.lookup (Runtime class dictionary)
- enumerations.Enumeration - **DECLARES_METHOD** -> enumerations.Enumeration.inject (Runtime class dictionary)
- enumerations.AttributeEnumItem - **INHERITS** -> enumerations.EnumItem (Runtime class __bases__)
- enumerations.AttributeEnumItem - **DECLARES_METHOD** -> enumerations.AttributeEnumItem.get (Runtime class dictionary)
- enumerations.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)