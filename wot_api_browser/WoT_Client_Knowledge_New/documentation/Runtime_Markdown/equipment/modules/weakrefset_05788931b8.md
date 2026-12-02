# _weakrefset

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/_weakrefset
- **Objects:** 22
- **Updated:** 2026-12-02 10:57:12

## Objects

### _weakrefset

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/_weakrefset.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "WeakSet", 
    "_IterationGuard", 
    "ref"
  ]
}

### _weakrefset.WeakSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_commit_removals", 
    "add", 
    "clear", 
    "copy", 
    "difference", 
    "difference_update", 
    "discard", 
    "intersection", 
    "intersection_update", 
    "isdisjoint", 
    "issubset", 
    "issuperset", 
    "pop", 
    "remove", 
    "symmetric_difference", 
    "symmetric_difference_update", 
    "union", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### _weakrefset.WeakSet._commit_removals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_weakrefset.WeakSet"
}

### _weakrefset.WeakSet.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_weakrefset.WeakSet"
}

### _weakrefset.WeakSet.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_weakrefset.WeakSet"
}

### _weakrefset.WeakSet.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_weakrefset.WeakSet"
}

### _weakrefset.WeakSet.difference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_weakrefset.WeakSet"
}

### _weakrefset.WeakSet.difference_update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_weakrefset.WeakSet"
}

### _weakrefset.WeakSet.discard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_weakrefset.WeakSet"
}

### _weakrefset.WeakSet.intersection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_weakrefset.WeakSet"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### _weakrefset.WeakSet.intersection_update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_weakrefset.WeakSet"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### _weakrefset.WeakSet.isdisjoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_weakrefset.WeakSet"
}

### _weakrefset.WeakSet.issubset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_weakrefset.WeakSet"
}

### _weakrefset.WeakSet.issuperset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_weakrefset.WeakSet"
}

### _weakrefset.WeakSet.pop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_weakrefset.WeakSet"
}

### _weakrefset.WeakSet.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_weakrefset.WeakSet"
}

### _weakrefset.WeakSet.symmetric_difference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_weakrefset.WeakSet"
}

**Additional Topics:** Statistics and Analytics

### _weakrefset.WeakSet.symmetric_difference_update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_weakrefset.WeakSet"
}

**Additional Topics:** Statistics and Analytics

### _weakrefset.WeakSet.union

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_weakrefset.WeakSet"
}

### _weakrefset.WeakSet.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_weakrefset.WeakSet"
}

### _weakrefset._IterationGuard

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### _weakrefset.ref

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- _weakrefset._IterationGuard - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- _weakrefset.WeakSet - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- _weakrefset.WeakSet - **DECLARES_METHOD** -> _weakrefset.WeakSet.issubset (Runtime class dictionary)
- _weakrefset.WeakSet - **DECLARES_METHOD** -> _weakrefset.WeakSet.symmetric_difference (Runtime class dictionary)
- _weakrefset.WeakSet - **DECLARES_METHOD** -> _weakrefset.WeakSet.pop (Runtime class dictionary)
- _weakrefset.WeakSet - **DECLARES_METHOD** -> _weakrefset.WeakSet.issuperset (Runtime class dictionary)
- _weakrefset.WeakSet - **DECLARES_METHOD** -> _weakrefset.WeakSet.intersection_update (Runtime class dictionary)
- _weakrefset.WeakSet - **DECLARES_METHOD** -> _weakrefset.WeakSet._commit_removals (Runtime class dictionary)
- _weakrefset.WeakSet - **DECLARES_METHOD** -> _weakrefset.WeakSet.intersection (Runtime class dictionary)
- _weakrefset.WeakSet - **DECLARES_METHOD** -> _weakrefset.WeakSet.difference (Runtime class dictionary)
- _weakrefset.WeakSet - **DECLARES_METHOD** -> _weakrefset.WeakSet.difference_update (Runtime class dictionary)
- _weakrefset.WeakSet - **DECLARES_METHOD** -> _weakrefset.WeakSet.union (Runtime class dictionary)
- _weakrefset.WeakSet - **DECLARES_METHOD** -> _weakrefset.WeakSet.add (Runtime class dictionary)
- _weakrefset.WeakSet - **DECLARES_METHOD** -> _weakrefset.WeakSet.symmetric_difference_update (Runtime class dictionary)
- _weakrefset.WeakSet - **DECLARES_METHOD** -> _weakrefset.WeakSet.update (Runtime class dictionary)
- _weakrefset.WeakSet - **DECLARES_METHOD** -> _weakrefset.WeakSet.copy (Runtime class dictionary)
- _weakrefset.WeakSet - **DECLARES_METHOD** -> _weakrefset.WeakSet.isdisjoint (Runtime class dictionary)
- _weakrefset.WeakSet - **DECLARES_METHOD** -> _weakrefset.WeakSet.clear (Runtime class dictionary)
- _weakrefset.WeakSet - **DECLARES_METHOD** -> _weakrefset.WeakSet.remove (Runtime class dictionary)
- _weakrefset.WeakSet - **DECLARES_METHOD** -> _weakrefset.WeakSet.discard (Runtime class dictionary)
- _weakrefset.ref - **INHERITS** -> __builtin__.object (Runtime class __bases__)