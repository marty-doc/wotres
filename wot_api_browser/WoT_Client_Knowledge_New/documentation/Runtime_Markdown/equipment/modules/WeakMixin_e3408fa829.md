# WeakMixin

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/WeakMixin
- **Objects:** 6
- **Updated:** 2026-12-02 10:57:11

## Objects

### WeakMixin

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/WeakMixin.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "Tapped", 
    "WeakMixin", 
    "absolute_import", 
    "getmodule", 
    "viewitems", 
    "weakref"
  ]
}

### WeakMixin.Tapped

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "tap"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### WeakMixin.Tapped.tap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *appliers, **props)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WeakMixin.Tapped"
}

### WeakMixin.WeakMixin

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

### WeakMixin.getmodule

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### WeakMixin.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- WeakMixin - **IMPORTS** -> weakref (Runtime module namespace reference)
- WeakMixin.WeakMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- WeakMixin.Tapped - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- WeakMixin.Tapped - **DECLARES_METHOD** -> WeakMixin.Tapped.tap (Runtime class dictionary)