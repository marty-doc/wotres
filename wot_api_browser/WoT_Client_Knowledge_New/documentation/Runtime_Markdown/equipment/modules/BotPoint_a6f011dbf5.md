# BotPoint

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/BotPoint
- **Objects:** 3
- **Updated:** 2026-12-02 10:56:45

## Objects

### BotPoint

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/BotPoint.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BigWorld", 
    "BotPoint", 
    "LOG_DEBUG", 
    "absolute_import"
  ]
}

### BotPoint.BotPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "BigWorld.UserDataObject"
  ]
}

### BotPoint.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

## Relationships

- BotPoint.BotPoint - **INHERITS** -> BigWorld.UserDataObject (Runtime class __bases__)
- BotPoint - **IMPORTS** -> BigWorld (Runtime module namespace reference)