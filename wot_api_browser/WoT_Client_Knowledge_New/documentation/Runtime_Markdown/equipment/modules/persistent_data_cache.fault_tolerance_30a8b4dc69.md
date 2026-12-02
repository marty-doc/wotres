# persistent_data_cache.fault_tolerance

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/persistent_data_cache.fault_tolerance
- **Objects:** 21
- **Updated:** 2026-12-02 11:22:26

## Objects

### persistent_data_cache.fault_tolerance

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/persistent_data_cache/fault_tolerance.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "FaultTolerance", 
    "_FAILED_TO_LOAD_COUNT_KEY", 
    "_FAILED_TO_LOAD_COUNT_LIMIT", 
    "_FAILED_TO_SAVE_COUNT_KEY", 
    "_FAILED_TO_SAVE_COUNT_LIMIT", 
    "_PREFS_NAME", 
    "_VERSION_KEY", 
    "_g_faultTolerance", 
    "_loadData", 
    "_logger", 
    "absolute_import", 
    "base64_utils", 
    "fini", 
    "getLogger", 
    "init", 
    "typing"
  ]
}

### persistent_data_cache.fault_tolerance.FaultTolerance

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_data", 
    "_increaseCount", 
    "_modified", 
    "_resetCount", 
    "_userPrefs", 
    "_version", 
    "fini", 
    "increaseFailedToLoadCount", 
    "increaseFailedToSaveCount", 
    "isLimitsReached", 
    "resetFailedToLoadCount", 
    "resetFailedToSaveCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache.fault_tolerance.FaultTolerance._increaseCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.fault_tolerance.FaultTolerance"
}

### persistent_data_cache.fault_tolerance.FaultTolerance._resetCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.fault_tolerance.FaultTolerance"
}

### persistent_data_cache.fault_tolerance.FaultTolerance.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.fault_tolerance.FaultTolerance"
}

### persistent_data_cache.fault_tolerance.FaultTolerance.increaseFailedToLoadCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, error)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.fault_tolerance.FaultTolerance"
}

### persistent_data_cache.fault_tolerance.FaultTolerance.increaseFailedToSaveCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, error)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.fault_tolerance.FaultTolerance"
}

### persistent_data_cache.fault_tolerance.FaultTolerance.isLimitsReached

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.fault_tolerance.FaultTolerance"
}

### persistent_data_cache.fault_tolerance.FaultTolerance.resetFailedToLoadCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.fault_tolerance.FaultTolerance"
}

### persistent_data_cache.fault_tolerance.FaultTolerance.resetFailedToSaveCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.fault_tolerance.FaultTolerance"
}

### persistent_data_cache.fault_tolerance._FAILED_TO_LOAD_COUNT_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

failedToLoadCount

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### persistent_data_cache.fault_tolerance._FAILED_TO_LOAD_COUNT_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### persistent_data_cache.fault_tolerance._FAILED_TO_SAVE_COUNT_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

failedToSaveCount

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### persistent_data_cache.fault_tolerance._FAILED_TO_SAVE_COUNT_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### persistent_data_cache.fault_tolerance._PREFS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pdcFaultTolerance

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### persistent_data_cache.fault_tolerance._VERSION_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

version

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### persistent_data_cache.fault_tolerance._loadData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (version, userPrefs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### persistent_data_cache.fault_tolerance._logger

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

### persistent_data_cache.fault_tolerance.fini

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### persistent_data_cache.fault_tolerance.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*names)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### persistent_data_cache.fault_tolerance.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (version, userPrefs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- persistent_data_cache.fault_tolerance.FaultTolerance - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- persistent_data_cache.fault_tolerance.FaultTolerance - **DECLARES_METHOD** -> persistent_data_cache.fault_tolerance.FaultTolerance._increaseCount (Runtime class dictionary)
- persistent_data_cache.fault_tolerance.FaultTolerance - **DECLARES_METHOD** -> persistent_data_cache.fault_tolerance.FaultTolerance._resetCount (Runtime class dictionary)
- persistent_data_cache.fault_tolerance.FaultTolerance - **DECLARES_METHOD** -> persistent_data_cache.fault_tolerance.FaultTolerance.isLimitsReached (Runtime class dictionary)
- persistent_data_cache.fault_tolerance.FaultTolerance - **DECLARES_METHOD** -> persistent_data_cache.fault_tolerance.FaultTolerance.resetFailedToLoadCount (Runtime class dictionary)
- persistent_data_cache.fault_tolerance.FaultTolerance - **DECLARES_METHOD** -> persistent_data_cache.fault_tolerance.FaultTolerance.fini (Runtime class dictionary)
- persistent_data_cache.fault_tolerance.FaultTolerance - **DECLARES_METHOD** -> persistent_data_cache.fault_tolerance.FaultTolerance.increaseFailedToSaveCount (Runtime class dictionary)
- persistent_data_cache.fault_tolerance.FaultTolerance - **DECLARES_METHOD** -> persistent_data_cache.fault_tolerance.FaultTolerance.increaseFailedToLoadCount (Runtime class dictionary)
- persistent_data_cache.fault_tolerance.FaultTolerance - **DECLARES_METHOD** -> persistent_data_cache.fault_tolerance.FaultTolerance.resetFailedToSaveCount (Runtime class dictionary)
- persistent_data_cache.fault_tolerance - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- persistent_data_cache.fault_tolerance - **IMPORTS** -> typing (Runtime module namespace reference)
- persistent_data_cache.fault_tolerance - **IMPORTS** -> helpers.base64_utils (Runtime module namespace reference)