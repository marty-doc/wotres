# past.utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/past.utils
- **Objects:** 7
- **Updated:** 2026-12-02 11:22:25

## Objects

### past.utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/future-1.0.0/past/utils/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "PY2", 
    "PY3", 
    "PYPY", 
    "native", 
    "numbers", 
    "old_div", 
    "sys", 
    "with_metaclass"
  ]
}

### past.utils.PY2

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### past.utils.PY3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### past.utils.PYPY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### past.utils.native

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### past.utils.old_div

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### past.utils.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

## Relationships

- past.utils - **IMPORTS** -> sys (Runtime module namespace reference)
- past.utils - **IMPORTS** -> numbers (Runtime module namespace reference)