# helpers.uniprof.regions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.uniprof.regions
- **Objects:** 10
- **Updated:** 2026-12-02 11:18:22

## Objects

### helpers.uniprof.regions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/uniprof/regions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "_MAX_RGB_COLOR", 
    "_RegionDecorator", 
    "_logger", 
    "_makeColorFromLabel", 
    "_regions", 
    "absolute_import", 
    "enterToRegion", 
    "exitFromRegion", 
    "functools", 
    "logging", 
    "regionDecorator"
  ]
}

### helpers.uniprof.regions._MAX_RGB_COLOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

16581375

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.uniprof.regions._RegionDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_enter", 
    "_exit", 
    "_label", 
    "_trackEnter", 
    "_trackExit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model

### helpers.uniprof.regions._RegionDecorator._enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.uniprof.regions._RegionDecorator"
}

**Additional Topics:** Python API and Object Model

### helpers.uniprof.regions._RegionDecorator._exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.uniprof.regions._RegionDecorator"
}

**Additional Topics:** Python API and Object Model

### helpers.uniprof.regions._logger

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

### helpers.uniprof.regions._makeColorFromLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (label)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.uniprof.regions.enterToRegion

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.uniprof.regions.exitFromRegion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (label)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.uniprof.regions.regionDecorator

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

## Relationships

- helpers.uniprof.regions - **IMPORTS** -> functools (Runtime module namespace reference)
- helpers.uniprof.regions - **IMPORTS** -> logging (Runtime module namespace reference)
- helpers.uniprof.regions - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- helpers.uniprof.regions - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- helpers.uniprof.regions._RegionDecorator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.uniprof.regions._RegionDecorator - **DECLARES_METHOD** -> helpers.uniprof.regions._RegionDecorator._enter (Runtime class dictionary)
- helpers.uniprof.regions._RegionDecorator - **DECLARES_METHOD** -> helpers.uniprof.regions._RegionDecorator._exit (Runtime class dictionary)