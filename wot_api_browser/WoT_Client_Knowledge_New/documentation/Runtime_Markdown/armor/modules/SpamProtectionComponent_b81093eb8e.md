# SpamProtectionComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Armor and Protection
- **Identifier:** REPL://module/SpamProtectionComponent
- **Objects:** 3
- **Updated:** 2026-12-02 10:57:05

## Objects

### SpamProtectionComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/SpamProtectionComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "SpamProtectionComponent", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpamProtectionComponent.SpamProtectionComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpamProtectionComponent._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- SpamProtectionComponent - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- SpamProtectionComponent - **IMPORTS** -> logging (Runtime module namespace reference)
- SpamProtectionComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- SpamProtectionComponent.SpamProtectionComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)