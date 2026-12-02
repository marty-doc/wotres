# data_structures

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/data_structures
- **Objects:** 22
- **Updated:** 2026-12-02 10:58:50

## Objects

### data_structures

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/data_structures.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DictObj", 
    "DynamicFactorCollectorKeyError", 
    "OrderedSet", 
    "PICKLER_PROTOCOL_METHODS", 
    "ParametrisedFactoryDefaultDict", 
    "SoftException", 
    "VariableState", 
    "absolute_import", 
    "defaultdict"
  ]
}

### data_structures.DictObj

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

### data_structures.DynamicFactorCollectorKeyError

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

### data_structures.OrderedSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "add", 
    "clear", 
    "difference", 
    "difference_update", 
    "discard", 
    "insert", 
    "intersection", 
    "intersection_update", 
    "remove", 
    "symmetric_difference", 
    "symmetric_difference_update", 
    "union", 
    "update"
  ], 
  "bases": [
    "__builtin__.set"
  ]
}

### data_structures.OrderedSet.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, element)

**Attributes and Metadata (JSON):**

{
  "owner_class": "data_structures.OrderedSet"
}

### data_structures.OrderedSet.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "data_structures.OrderedSet"
}

### data_structures.OrderedSet.difference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "data_structures.OrderedSet"
}

### data_structures.OrderedSet.difference_update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "data_structures.OrderedSet"
}

### data_structures.OrderedSet.discard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, element)

**Attributes and Metadata (JSON):**

{
  "owner_class": "data_structures.OrderedSet"
}

### data_structures.OrderedSet.insert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos, element)

**Attributes and Metadata (JSON):**

{
  "owner_class": "data_structures.OrderedSet"
}

### data_structures.OrderedSet.intersection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "data_structures.OrderedSet"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### data_structures.OrderedSet.intersection_update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "data_structures.OrderedSet"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### data_structures.OrderedSet.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, element)

**Attributes and Metadata (JSON):**

{
  "owner_class": "data_structures.OrderedSet"
}

### data_structures.OrderedSet.symmetric_difference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "data_structures.OrderedSet"
}

**Additional Topics:** Statistics and Analytics

### data_structures.OrderedSet.symmetric_difference_update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "data_structures.OrderedSet"
}

**Additional Topics:** Statistics and Analytics

### data_structures.OrderedSet.union

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "data_structures.OrderedSet"
}

### data_structures.OrderedSet.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "data_structures.OrderedSet"
}

### data_structures.ParametrisedFactoryDefaultDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "collections.defaultdict"
  ]
}

### data_structures.SoftException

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

### data_structures.VariableState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_description"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### data_structures.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication

### data_structures.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "data_structures.defaultdict"
}

## Relationships

- data_structures.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- data_structures.defaultdict - **DECLARES_METHOD** -> data_structures.defaultdict.copy (Runtime class dictionary)
- data_structures.VariableState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- data_structures.DictObj - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- data_structures.DynamicFactorCollectorKeyError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- data_structures.ParametrisedFactoryDefaultDict - **INHERITS** -> collections.defaultdict (Runtime class __bases__)
- data_structures.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- data_structures.OrderedSet - **INHERITS** -> __builtin__.set (Runtime class __bases__)
- data_structures.OrderedSet - **DECLARES_METHOD** -> data_structures.OrderedSet.difference_update (Runtime class dictionary)
- data_structures.OrderedSet - **DECLARES_METHOD** -> data_structures.OrderedSet.symmetric_difference_update (Runtime class dictionary)
- data_structures.OrderedSet - **DECLARES_METHOD** -> data_structures.OrderedSet.symmetric_difference (Runtime class dictionary)
- data_structures.OrderedSet - **DECLARES_METHOD** -> data_structures.OrderedSet.update (Runtime class dictionary)
- data_structures.OrderedSet - **DECLARES_METHOD** -> data_structures.OrderedSet.remove (Runtime class dictionary)
- data_structures.OrderedSet - **DECLARES_METHOD** -> data_structures.OrderedSet.difference (Runtime class dictionary)
- data_structures.OrderedSet - **DECLARES_METHOD** -> data_structures.OrderedSet.insert (Runtime class dictionary)
- data_structures.OrderedSet - **DECLARES_METHOD** -> data_structures.OrderedSet.intersection (Runtime class dictionary)
- data_structures.OrderedSet - **DECLARES_METHOD** -> data_structures.OrderedSet.union (Runtime class dictionary)
- data_structures.OrderedSet - **DECLARES_METHOD** -> data_structures.OrderedSet.clear (Runtime class dictionary)
- data_structures.OrderedSet - **DECLARES_METHOD** -> data_structures.OrderedSet.intersection_update (Runtime class dictionary)
- data_structures.OrderedSet - **DECLARES_METHOD** -> data_structures.OrderedSet.add (Runtime class dictionary)
- data_structures.OrderedSet - **DECLARES_METHOD** -> data_structures.OrderedSet.discard (Runtime class dictionary)