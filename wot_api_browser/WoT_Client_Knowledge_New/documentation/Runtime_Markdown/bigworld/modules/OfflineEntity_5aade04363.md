# OfflineEntity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/OfflineEntity
- **Objects:** 6
- **Updated:** 2026-12-02 10:57:00

## Objects

### OfflineEntity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/OfflineEntity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "OfflineEntity", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### OfflineEntity.OfflineEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "handleKeyEvent", 
    "inputHandler", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "prerequisites"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### OfflineEntity.OfflineEntity.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OfflineEntity.OfflineEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### OfflineEntity.OfflineEntity.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OfflineEntity.OfflineEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### OfflineEntity.OfflineEntity.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OfflineEntity.OfflineEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### OfflineEntity.OfflineEntity.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OfflineEntity.OfflineEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

## Relationships

- OfflineEntity.OfflineEntity - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- OfflineEntity.OfflineEntity - **DECLARES_METHOD** -> OfflineEntity.OfflineEntity.handleKeyEvent (Runtime class dictionary)
- OfflineEntity.OfflineEntity - **DECLARES_METHOD** -> OfflineEntity.OfflineEntity.prerequisites (Runtime class dictionary)
- OfflineEntity.OfflineEntity - **DECLARES_METHOD** -> OfflineEntity.OfflineEntity.onEnterWorld (Runtime class dictionary)
- OfflineEntity.OfflineEntity - **DECLARES_METHOD** -> OfflineEntity.OfflineEntity.onLeaveWorld (Runtime class dictionary)
- OfflineEntity - **IMPORTS** -> BigWorld (Runtime module namespace reference)