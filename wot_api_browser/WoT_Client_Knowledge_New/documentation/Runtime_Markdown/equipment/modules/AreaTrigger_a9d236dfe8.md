# AreaTrigger

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/AreaTrigger
- **Objects:** 3
- **Updated:** 2026-12-02 10:56:35

## Objects

### AreaTrigger

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AreaTrigger.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "AreaTrigger", 
    "BigWorld", 
    "TriggersManager", 
    "absolute_import"
  ]
}

### AreaTrigger.AreaTrigger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy"
  ], 
  "bases": [
    "BigWorld.UserDataObject"
  ]
}

### AreaTrigger.AreaTrigger.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaTrigger.AreaTrigger"
}

**Additional Topics:** Damage and Destruction

## Relationships

- AreaTrigger - **IMPORTS** -> TriggersManager (Runtime module namespace reference)
- AreaTrigger.AreaTrigger - **INHERITS** -> BigWorld.UserDataObject (Runtime class __bases__)
- AreaTrigger.AreaTrigger - **DECLARES_METHOD** -> AreaTrigger.AreaTrigger.destroy (Runtime class dictionary)
- AreaTrigger - **IMPORTS** -> BigWorld (Runtime module namespace reference)