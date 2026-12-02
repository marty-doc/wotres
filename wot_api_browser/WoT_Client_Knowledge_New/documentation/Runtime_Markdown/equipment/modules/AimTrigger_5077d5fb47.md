# AimTrigger

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/AimTrigger
- **Objects:** 3
- **Updated:** 2026-12-02 10:56:35

## Objects

### AimTrigger

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AimTrigger.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "AimTrigger", 
    "BigWorld", 
    "TriggersManager", 
    "absolute_import"
  ]
}

### AimTrigger.AimTrigger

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

### AimTrigger.AimTrigger.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AimTrigger.AimTrigger"
}

**Additional Topics:** Damage and Destruction

## Relationships

- AimTrigger - **IMPORTS** -> TriggersManager (Runtime module namespace reference)
- AimTrigger.AimTrigger - **INHERITS** -> BigWorld.UserDataObject (Runtime class __bases__)
- AimTrigger.AimTrigger - **DECLARES_METHOD** -> AimTrigger.AimTrigger.destroy (Runtime class dictionary)
- AimTrigger - **IMPORTS** -> BigWorld (Runtime module namespace reference)