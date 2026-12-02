# WeakMethod

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/WeakMethod
- **Objects:** 4
- **Updated:** 2026-12-02 10:57:11

## Objects

### WeakMethod

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/WeakMethod.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "WeakMethod", 
    "WeakMethodProxy", 
    "absolute_import", 
    "ref"
  ]
}

### WeakMethod.WeakMethod

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_alive", 
    "_func_ref", 
    "_meth_type"
  ], 
  "bases": [
    "__builtin__.weakref"
  ]
}

### WeakMethod.WeakMethodProxy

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

### WeakMethod.ref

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

- WeakMethod.WeakMethodProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- WeakMethod.WeakMethod - **INHERITS** -> __builtin__.weakref (Runtime class __bases__)
- WeakMethod.ref - **INHERITS** -> __builtin__.object (Runtime class __bases__)