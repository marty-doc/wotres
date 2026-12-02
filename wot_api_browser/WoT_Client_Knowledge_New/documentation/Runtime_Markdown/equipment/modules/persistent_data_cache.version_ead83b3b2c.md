# persistent_data_cache.version

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/persistent_data_cache.version
- **Objects:** 4
- **Updated:** 2026-12-02 11:22:26

## Objects

### persistent_data_cache.version

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/persistent_data_cache/version.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_logger", 
    "absolute_import", 
    "constants", 
    "getClientPDCVersion", 
    "getLogger", 
    "typing", 
    "version"
  ]
}

### persistent_data_cache.version._logger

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

**Additional Topics:** Logging and Diagnostics

### persistent_data_cache.version.getClientPDCVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### persistent_data_cache.version.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*names)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

## Relationships

- persistent_data_cache.version - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- persistent_data_cache.version - **IMPORTS** -> helpers.version (Runtime module namespace reference)
- persistent_data_cache.version - **IMPORTS** -> typing (Runtime module namespace reference)
- persistent_data_cache.version - **IMPORTS** -> constants (Runtime module namespace reference)