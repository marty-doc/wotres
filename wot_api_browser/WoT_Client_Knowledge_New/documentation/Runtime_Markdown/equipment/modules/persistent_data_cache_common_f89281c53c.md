# persistent_data_cache_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/persistent_data_cache_common
- **Objects:** 13
- **Updated:** 2026-12-02 11:22:26

## Objects

### persistent_data_cache_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/persistent_data_cache_common/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "DEFAULT_SAVING_TIMEOUT", 
    "ForceCreatingPDCManager", 
    "SoftException", 
    "_g_manager", 
    "_logger", 
    "absolute_import", 
    "cached_data", 
    "caches", 
    "common", 
    "configs", 
    "data_providers", 
    "defaultSerializer", 
    "events", 
    "fini", 
    "getLogger", 
    "init", 
    "isEnabled", 
    "load", 
    "manager", 
    "save", 
    "serializers", 
    "start", 
    "typing", 
    "wg_async"
  ]
}

### persistent_data_cache_common.DEFAULT_SAVING_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

120.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Timers and Scheduling

### persistent_data_cache_common.ForceCreatingPDCManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_loadData"
  ], 
  "bases": [
    "persistent_data_cache_common.manager.DefaultPDCManager"
  ]
}

### persistent_data_cache_common.ForceCreatingPDCManager._loadData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataProvider)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.ForceCreatingPDCManager"
}

### persistent_data_cache_common.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics

### persistent_data_cache_common._logger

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

### persistent_data_cache_common.fini

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### persistent_data_cache_common.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*names)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### persistent_data_cache_common.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mgr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### persistent_data_cache_common.isEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### persistent_data_cache_common.load

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### persistent_data_cache_common.save

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### persistent_data_cache_common.start

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- persistent_data_cache_common - **IMPORTS** -> persistent_data_cache_common.data_providers (Runtime module namespace reference)
- persistent_data_cache_common - **IMPORTS** -> persistent_data_cache_common.cached_data (Runtime module namespace reference)
- persistent_data_cache_common - **IMPORTS** -> typing (Runtime module namespace reference)
- persistent_data_cache_common - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- persistent_data_cache_common - **IMPORTS** -> persistent_data_cache_common.manager (Runtime module namespace reference)
- persistent_data_cache_common.ForceCreatingPDCManager - **INHERITS** -> persistent_data_cache_common.manager.DefaultPDCManager (Runtime class __bases__)
- persistent_data_cache_common.ForceCreatingPDCManager - **DECLARES_METHOD** -> persistent_data_cache_common.ForceCreatingPDCManager._loadData (Runtime class dictionary)
- persistent_data_cache_common - **IMPORTS** -> persistent_data_cache_common.configs (Runtime module namespace reference)
- persistent_data_cache_common.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- persistent_data_cache_common - **IMPORTS** -> persistent_data_cache_common.serializers (Runtime module namespace reference)
- persistent_data_cache_common - **IMPORTS** -> persistent_data_cache_common.common (Runtime module namespace reference)
- persistent_data_cache_common - **IMPORTS** -> wg_async (Runtime module namespace reference)
- persistent_data_cache_common - **IMPORTS** -> persistent_data_cache_common.events (Runtime module namespace reference)
- persistent_data_cache_common - **IMPORTS** -> persistent_data_cache_common.caches (Runtime module namespace reference)