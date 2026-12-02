# helpers.uniprof

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.uniprof
- **Objects:** 6
- **Updated:** 2026-12-02 11:18:21

## Objects

### helpers.uniprof

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/uniprof/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "_IS_REGION_SUPPORTED", 
    "_isRegionSupported", 
    "absolute_import", 
    "enterToRegion", 
    "exitFromRegion", 
    "regionDecorator", 
    "regions"
  ]
}

### helpers.uniprof._IS_REGION_SUPPORTED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### helpers.uniprof._isRegionSupported

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.uniprof.enterToRegion

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.uniprof.exitFromRegion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (label)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.uniprof.regionDecorator

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

## Relationships

- helpers.uniprof - **IMPORTS** -> helpers.uniprof.regions (Runtime module namespace reference)
- helpers.uniprof - **IMPORTS** -> BigWorld (Runtime module namespace reference)