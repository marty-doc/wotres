# LimitedVisibilityEntity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/LimitedVisibilityEntity
- **Objects:** 4
- **Updated:** 2026-12-02 10:56:59

## Objects

### LimitedVisibilityEntity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/LimitedVisibilityEntity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "EmptyEntity", 
    "LimitedVisibilityEntity", 
    "absolute_import"
  ]
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables

### LimitedVisibilityEntity.EmptyEntity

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

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables

### LimitedVisibilityEntity.EmptyEntity.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LimitedVisibilityEntity.EmptyEntity"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables

### LimitedVisibilityEntity.LimitedVisibilityEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "EmptyEntity.EmptyEntity"
  ]
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables

## Relationships

- LimitedVisibilityEntity.LimitedVisibilityEntity - **INHERITS** -> EmptyEntity.EmptyEntity (Runtime class __bases__)
- LimitedVisibilityEntity.EmptyEntity - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- LimitedVisibilityEntity.EmptyEntity - **DECLARES_METHOD** -> LimitedVisibilityEntity.EmptyEntity.onLeaveWorld (Runtime class dictionary)