# repr

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/repr
- **Objects:** 19
- **Updated:** 2026-12-02 11:22:34

## Objects

### repr

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/repr.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "Repr", 
    "_possibly_sorted", 
    "aRepr", 
    "islice", 
    "repr"
  ]
}

### repr.Repr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_repr_iterable", 
    "repr", 
    "repr1", 
    "repr_array", 
    "repr_deque", 
    "repr_dict", 
    "repr_frozenset", 
    "repr_instance", 
    "repr_list", 
    "repr_long", 
    "repr_set", 
    "repr_str", 
    "repr_tuple"
  ], 
  "bases": []
}

### repr.Repr._repr_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x)

**Attributes and Metadata (JSON):**

{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr1

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr_array

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr_deque

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr_dict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr_frozenset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr_instance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr_list

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr_long

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr_set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr_str

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "repr.Repr"
}

### repr.Repr.repr_tuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "repr.Repr"
}

### repr._possibly_sorted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### repr.islice

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

islice(iterable, [start,] stop [, step]) --> islice object

Return an iterator whose next() method returns selected values from an
iterable.  If start is specified, will skip all preceding elements;
otherwise, start defaults to zero.  Step defaults to one.  If
specified as another value, step determines how many values are 
skipped between successive calls.  Works like a slice() on a list
but returns an iterator.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication

### repr.islice.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "repr.islice"
}

### repr.repr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self, x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- repr.Repr - **DECLARES_METHOD** -> repr.Repr.repr_instance (Runtime class dictionary)
- repr.Repr - **DECLARES_METHOD** -> repr.Repr.repr_array (Runtime class dictionary)
- repr.Repr - **DECLARES_METHOD** -> repr.Repr.repr_frozenset (Runtime class dictionary)
- repr.Repr - **DECLARES_METHOD** -> repr.Repr.repr_list (Runtime class dictionary)
- repr.Repr - **DECLARES_METHOD** -> repr.Repr.repr_str (Runtime class dictionary)
- repr.Repr - **DECLARES_METHOD** -> repr.Repr.repr_long (Runtime class dictionary)
- repr.Repr - **DECLARES_METHOD** -> repr.Repr.repr_dict (Runtime class dictionary)
- repr.Repr - **DECLARES_METHOD** -> repr.Repr.repr (Runtime class dictionary)
- repr.Repr - **DECLARES_METHOD** -> repr.Repr.repr1 (Runtime class dictionary)
- repr.Repr - **DECLARES_METHOD** -> repr.Repr._repr_iterable (Runtime class dictionary)
- repr.Repr - **DECLARES_METHOD** -> repr.Repr.repr_set (Runtime class dictionary)
- repr.Repr - **DECLARES_METHOD** -> repr.Repr.repr_tuple (Runtime class dictionary)
- repr.Repr - **DECLARES_METHOD** -> repr.Repr.repr_deque (Runtime class dictionary)
- repr.islice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- repr.islice - **DECLARES_METHOD** -> repr.islice.next (Runtime class dictionary)