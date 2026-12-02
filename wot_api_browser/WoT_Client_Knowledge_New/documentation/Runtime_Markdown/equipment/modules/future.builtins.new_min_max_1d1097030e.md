# future.builtins.new_min_max

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/future.builtins.new_min_max
- **Objects:** 6
- **Updated:** 2026-12-02 10:59:58

## Objects

### future.builtins.new_min_max

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/future-1.0.0/future/builtins/new_min_max.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_SENTINEL", 
    "_builtin_max", 
    "_builtin_min", 
    "itertools", 
    "new_min_max", 
    "newmax", 
    "newmin", 
    "utils"
  ]
}

**Additional Topics:** Python API and Object Model

### future.builtins.new_min_max._builtin_max

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

max(iterable[, key=func]) -> value
max(a, b, c, ...[, key=func]) -> value

With a single iterable argument, return its largest item.
With two or more arguments, return the largest argument.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### future.builtins.new_min_max._builtin_min

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

min(iterable[, key=func]) -> value
min(a, b, c, ...[, key=func]) -> value

With a single iterable argument, return its smallest item.
With two or more arguments, return the smallest argument.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### future.builtins.new_min_max.new_min_max

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_builtin_func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### future.builtins.new_min_max.newmax

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### future.builtins.new_min_max.newmin

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

## Relationships

- future.builtins.new_min_max - **IMPORTS** -> itertools (Runtime module namespace reference)
- future.builtins.new_min_max - **IMPORTS** -> future.utils (Runtime module namespace reference)