# functools

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/functools
- **Objects:** 7
- **Updated:** 2026-12-02 10:59:57

## Objects

### functools

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/functools.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "WRAPPER_ASSIGNMENTS", 
    "WRAPPER_UPDATES", 
    "cmp_to_key", 
    "partial", 
    "reduce", 
    "total_ordering", 
    "update_wrapper", 
    "wraps"
  ]
}

### functools.cmp_to_key

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mycmp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### functools.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### functools.reduce

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

reduce(function, sequence[, initial]) -> value

Apply a function of two arguments cumulatively to the items of a sequence,
from left to right, so as to reduce the sequence to a single value.
For example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates
((((1+2)+3)+4)+5).  If initial is present, it is placed before the items
of the sequence in the calculation, and serves as a default when the
sequence is empty.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### functools.total_ordering

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### functools.update_wrapper

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### functools.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- functools.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)