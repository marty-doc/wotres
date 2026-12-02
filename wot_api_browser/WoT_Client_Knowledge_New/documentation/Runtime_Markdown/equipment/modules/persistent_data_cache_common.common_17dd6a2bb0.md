# persistent_data_cache_common.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/persistent_data_cache_common.common
- **Objects:** 10
- **Updated:** 2026-12-02 11:22:26

## Objects

### persistent_data_cache_common.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/persistent_data_cache_common/common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "DEFAULT_SAVING_TIMEOUT", 
    "LOGGER_NAME", 
    "MeasureExecutionTime", 
    "_logger", 
    "absolute_import", 
    "contextmanager", 
    "getLogger", 
    "logging", 
    "time", 
    "typing"
  ]
}

### persistent_data_cache_common.common.DEFAULT_SAVING_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

120.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Timers and Scheduling

### persistent_data_cache_common.common.LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

PersistentDataCache

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Logging and Diagnostics

### persistent_data_cache_common.common.MeasureExecutionTime

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_createMetricName", 
    "_logger", 
    "_metricName", 
    "_totalTime", 
    "printTotalTime", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.common.MeasureExecutionTime._createMetricName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.common.MeasureExecutionTime"
}

**Additional Topics:** Statistics and Analytics

### persistent_data_cache_common.common.MeasureExecutionTime.printTotalTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.common.MeasureExecutionTime"
}

### persistent_data_cache_common.common.MeasureExecutionTime.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.common.MeasureExecutionTime"
}

### persistent_data_cache_common.common._logger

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

### persistent_data_cache_common.common.contextmanager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### persistent_data_cache_common.common.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*names)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

## Relationships

- persistent_data_cache_common.common.MeasureExecutionTime - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.common.MeasureExecutionTime - **DECLARES_METHOD** -> persistent_data_cache_common.common.MeasureExecutionTime.start (Runtime class dictionary)
- persistent_data_cache_common.common.MeasureExecutionTime - **DECLARES_METHOD** -> persistent_data_cache_common.common.MeasureExecutionTime.printTotalTime (Runtime class dictionary)
- persistent_data_cache_common.common.MeasureExecutionTime - **DECLARES_METHOD** -> persistent_data_cache_common.common.MeasureExecutionTime._createMetricName (Runtime class dictionary)
- persistent_data_cache_common.common - **IMPORTS** -> logging (Runtime module namespace reference)
- persistent_data_cache_common.common - **IMPORTS** -> time (Runtime module namespace reference)
- persistent_data_cache_common.common - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- persistent_data_cache_common.common - **IMPORTS** -> typing (Runtime module namespace reference)