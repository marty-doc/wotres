# items.named_vector

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.named_vector
- **Objects:** 5
- **Updated:** 2026-12-02 11:20:13

## Objects

### items.named_vector

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/named_vector.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "NamedVector", 
    "absolute_import", 
    "defaultdict", 
    "iteritems"
  ]
}

### items.named_vector.NamedVector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [], 
  "bases": [
    "collections.defaultdict"
  ]
}

### items.named_vector.defaultdict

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

### items.named_vector.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.named_vector.defaultdict"
}

### items.named_vector.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- items.named_vector.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- items.named_vector.defaultdict - **DECLARES_METHOD** -> items.named_vector.defaultdict.copy (Runtime class dictionary)
- items.named_vector.NamedVector - **INHERITS** -> collections.defaultdict (Runtime class __bases__)