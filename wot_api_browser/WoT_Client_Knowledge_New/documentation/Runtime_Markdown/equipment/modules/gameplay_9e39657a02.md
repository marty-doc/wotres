# gameplay

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gameplay
- **Objects:** 2
- **Updated:** 2026-12-02 11:00:03

## Objects

### gameplay

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gameplay/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "absolute_import", 
    "blockers", 
    "delegator", 
    "getGameplayConfig", 
    "listeners", 
    "machine", 
    "observers", 
    "states"
  ]
}

### gameplay.getGameplayConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

## Relationships

- gameplay - **IMPORTS** -> gameplay.machine (Runtime module namespace reference)
- gameplay - **IMPORTS** -> gameplay.observers (Runtime module namespace reference)
- gameplay - **IMPORTS** -> gameplay.blockers (Runtime module namespace reference)
- gameplay - **IMPORTS** -> gameplay.states (Runtime module namespace reference)
- gameplay - **IMPORTS** -> gameplay.listeners (Runtime module namespace reference)
- gameplay - **IMPORTS** -> gameplay.delegator (Runtime module namespace reference)