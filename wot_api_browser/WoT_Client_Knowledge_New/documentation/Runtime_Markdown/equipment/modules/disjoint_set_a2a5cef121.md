# disjoint_set

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/disjoint_set
- **Objects:** 13
- **Updated:** 2026-12-02 10:58:51

## Objects

### disjoint_set

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/disjoint_set.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "DisjointSet", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "typing", 
    "viewvalues"
  ]
}

### disjoint_set.DisjointSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "add", 
    "clear", 
    "fromIterables", 
    "getRoot", 
    "getSubset", 
    "inSameSubset", 
    "nsubsets", 
    "subsets", 
    "union"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### disjoint_set.DisjointSet.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, element)

**Attributes and Metadata (JSON):**

{
  "owner_class": "disjoint_set.DisjointSet"
}

### disjoint_set.DisjointSet.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "disjoint_set.DisjointSet"
}

### disjoint_set.DisjointSet.fromIterables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iterables)

**Attributes and Metadata (JSON):**

{
  "owner_class": "disjoint_set.DisjointSet"
}

### disjoint_set.DisjointSet.getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, element)

**Attributes and Metadata (JSON):**

{
  "owner_class": "disjoint_set.DisjointSet"
}

### disjoint_set.DisjointSet.getSubset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, element)

**Attributes and Metadata (JSON):**

{
  "owner_class": "disjoint_set.DisjointSet"
}

### disjoint_set.DisjointSet.inSameSubset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elementA, elementB)

**Attributes and Metadata (JSON):**

{
  "owner_class": "disjoint_set.DisjointSet"
}

### disjoint_set.DisjointSet.nsubsets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "disjoint_set.DisjointSet"
}

### disjoint_set.DisjointSet.subsets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "disjoint_set.DisjointSet"
}

### disjoint_set.DisjointSet.union

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, elementA, elementB)

**Attributes and Metadata (JSON):**

{
  "owner_class": "disjoint_set.DisjointSet"
}

### disjoint_set._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics

### disjoint_set.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- disjoint_set - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- disjoint_set.DisjointSet - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- disjoint_set.DisjointSet - **DECLARES_PROPERTY** -> disjoint_set.DisjointSet.nsubsets (Runtime property descriptor)
- disjoint_set.DisjointSet - **DECLARES_PROPERTY** -> disjoint_set.DisjointSet.subsets (Runtime property descriptor)
- disjoint_set.DisjointSet - **DECLARES_METHOD** -> disjoint_set.DisjointSet.union (Runtime class dictionary)
- disjoint_set.DisjointSet - **DECLARES_METHOD** -> disjoint_set.DisjointSet.inSameSubset (Runtime class dictionary)
- disjoint_set.DisjointSet - **DECLARES_METHOD** -> disjoint_set.DisjointSet.clear (Runtime class dictionary)
- disjoint_set.DisjointSet - **DECLARES_METHOD** -> disjoint_set.DisjointSet.getSubset (Runtime class dictionary)
- disjoint_set.DisjointSet - **DECLARES_METHOD** -> disjoint_set.DisjointSet.add (Runtime class dictionary)
- disjoint_set.DisjointSet - **DECLARES_METHOD** -> disjoint_set.DisjointSet.getRoot (Runtime class dictionary)
- disjoint_set.DisjointSet - **DECLARES_METHOD** -> disjoint_set.DisjointSet.fromIterables (Runtime class dictionary)
- disjoint_set - **IMPORTS** -> logging (Runtime module namespace reference)
- disjoint_set - **IMPORTS** -> typing (Runtime module namespace reference)