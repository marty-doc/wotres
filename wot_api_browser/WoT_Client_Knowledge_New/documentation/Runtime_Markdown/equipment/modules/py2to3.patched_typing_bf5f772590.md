# py2to3.patched_typing

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/py2to3.patched_typing
- **Objects:** 4
- **Updated:** 2026-12-02 11:22:31

## Objects

### py2to3.patched_typing

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/py2to3/patched_typing.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "Generic", 
    "PY2", 
    "_RuntimeGenericMeta", 
    "abc", 
    "absolute_import", 
    "typing"
  ]
}

### py2to3.patched_typing.Generic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### py2to3.patched_typing.PY2

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### py2to3.patched_typing._RuntimeGenericMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "abc.ABCMeta"
  ]
}

## Relationships

- py2to3.patched_typing._RuntimeGenericMeta - **INHERITS** -> abc.ABCMeta (Runtime class __bases__)
- py2to3.patched_typing - **IMPORTS** -> abc (Runtime module namespace reference)
- py2to3.patched_typing.Generic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- py2to3.patched_typing - **IMPORTS** -> typing (Runtime module namespace reference)