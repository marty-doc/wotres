# uilogging.helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/uilogging.helpers
- **Objects:** 5
- **Updated:** 2026-12-02 11:23:13

## Objects

### uilogging.helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "_LazyLoggerDescriptor", 
    "absolute_import", 
    "getClientPeripheryID", 
    "getClientSessionID", 
    "lazyUILogger", 
    "typing"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.helpers._LazyLoggerDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_LazyLoggerDescriptor__args", 
    "_LazyLoggerDescriptor__class", 
    "_LazyLoggerDescriptor__instance", 
    "_LazyLoggerDescriptor__kwargs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model, XML and Game Configuration

### uilogging.helpers.getClientPeripheryID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics

### uilogging.helpers.getClientSessionID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics

### uilogging.helpers.lazyUILogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (class_, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

## Relationships

- uilogging.helpers._LazyLoggerDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- uilogging.helpers - **IMPORTS** -> BigWorld (Runtime module namespace reference)