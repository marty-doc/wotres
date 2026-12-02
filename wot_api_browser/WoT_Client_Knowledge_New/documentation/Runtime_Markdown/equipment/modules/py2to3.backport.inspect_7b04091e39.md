# py2to3.backport.inspect

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/py2to3.backport.inspect
- **Objects:** 7
- **Updated:** 2026-12-02 11:22:31

## Objects

### py2to3.backport.inspect

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/py2to3/backport/inspect.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "PY3", 
    "_joinseq", 
    "_strseq", 
    "absolute_import", 
    "formatargspec", 
    "getargspec", 
    "inspect", 
    "lmap"
  ]
}

**Additional Topics:** Python API and Object Model

### py2to3.backport.inspect.PY3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Python API and Object Model

### py2to3.backport.inspect._joinseq

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seq)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### py2to3.backport.inspect._strseq

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### py2to3.backport.inspect.formatargspec

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### py2to3.backport.inspect.getargspec

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### py2to3.backport.inspect.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Maps and Environment, Python API and Object Model

## Relationships

- py2to3.backport.inspect - **IMPORTS** -> inspect (Runtime module namespace reference)