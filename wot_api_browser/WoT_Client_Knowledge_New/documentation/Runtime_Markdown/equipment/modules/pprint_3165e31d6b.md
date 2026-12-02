# pprint

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/pprint
- **Objects:** 24
- **Updated:** 2026-12-02 11:22:30

## Objects

### pprint

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/pprint.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "PrettyPrinter", 
    "_StringIO", 
    "_commajoin", 
    "_id", 
    "_len", 
    "_perfcheck", 
    "_recursion", 
    "_safe_repr", 
    "_sorted", 
    "_sys", 
    "_type", 
    "isreadable", 
    "isrecursive", 
    "pformat", 
    "pprint", 
    "saferepr", 
    "warnings"
  ]
}

### pprint.PrettyPrinter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_format", 
    "_repr", 
    "format", 
    "isreadable", 
    "isrecursive", 
    "pformat", 
    "pprint"
  ], 
  "bases": []
}

### pprint.PrettyPrinter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, object, stream, indent, allowance, context, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pprint.PrettyPrinter"
}

### pprint.PrettyPrinter._repr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, object, context, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pprint.PrettyPrinter"
}

### pprint.PrettyPrinter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, object, context, maxlevels, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pprint.PrettyPrinter"
}

### pprint.PrettyPrinter.isreadable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, object)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pprint.PrettyPrinter"
}

### pprint.PrettyPrinter.isrecursive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, object)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pprint.PrettyPrinter"
}

### pprint.PrettyPrinter.pformat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, object)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pprint.PrettyPrinter"
}

### pprint.PrettyPrinter.pprint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, object)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pprint.PrettyPrinter"
}

### pprint._StringIO

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

StringIO([s]) -- Return a StringIO-like stream for reading or writing

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pprint._commajoin

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> string

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pprint._id

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

id(object) -> integer

Return the identity of an object.  This is guaranteed to be unique among
simultaneously existing objects.  (Hint: it's the object's memory address.)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components

### pprint._len

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

len(object) -> integer

Return the number of items of a sequence or collection.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pprint._perfcheck

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pprint._recursion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pprint._safe_repr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object, context, maxlevels, level)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pprint._sorted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (iterable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pprint._type

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

type(object) -> the object's type
type(name, bases, dict) -> a new type

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pprint._type.mro

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

mro() -> list
return a type's method resolution order

**Attributes and Metadata (JSON):**

{
  "owner_class": "pprint._type"
}

### pprint.isreadable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pprint.isrecursive

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pprint.pformat

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pprint.pprint

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### pprint.saferepr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- pprint._type - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- pprint._type - **DECLARES_METHOD** -> pprint._type.mro (Runtime class dictionary)
- pprint - **IMPORTS** -> warnings (Runtime module namespace reference)
- pprint - **IMPORTS** -> sys (Runtime module namespace reference)
- pprint.PrettyPrinter - **DECLARES_METHOD** -> pprint.PrettyPrinter.pformat (Runtime class dictionary)
- pprint.PrettyPrinter - **DECLARES_METHOD** -> pprint.PrettyPrinter.isreadable (Runtime class dictionary)
- pprint.PrettyPrinter - **DECLARES_METHOD** -> pprint.PrettyPrinter.format (Runtime class dictionary)
- pprint.PrettyPrinter - **DECLARES_METHOD** -> pprint.PrettyPrinter._format (Runtime class dictionary)
- pprint.PrettyPrinter - **DECLARES_METHOD** -> pprint.PrettyPrinter.pprint (Runtime class dictionary)
- pprint.PrettyPrinter - **DECLARES_METHOD** -> pprint.PrettyPrinter._repr (Runtime class dictionary)
- pprint.PrettyPrinter - **DECLARES_METHOD** -> pprint.PrettyPrinter.isrecursive (Runtime class dictionary)