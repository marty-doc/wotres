# EmptyEntity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/EmptyEntity
- **Objects:** 3
- **Updated:** 2026-12-02 10:56:50

## Objects

### EmptyEntity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/EmptyEntity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "EmptyEntity", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### EmptyEntity.EmptyEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### EmptyEntity.EmptyEntity.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EmptyEntity.EmptyEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

## Relationships

- EmptyEntity.EmptyEntity - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- EmptyEntity.EmptyEntity - **DECLARES_METHOD** -> EmptyEntity.EmptyEntity.onLeaveWorld (Runtime class dictionary)
- EmptyEntity - **IMPORTS** -> BigWorld (Runtime module namespace reference)