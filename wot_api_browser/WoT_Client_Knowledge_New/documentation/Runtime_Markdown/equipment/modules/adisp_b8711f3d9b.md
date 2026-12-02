# adisp

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/adisp
- **Objects:** 15
- **Updated:** 2026-12-02 10:57:17

## Objects

### adisp

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/adisp.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "AdispException", 
    "CLEAR_TRACE", 
    "CallbackDispatcher", 
    "LOG_ERROR", 
    "LOG_WRAPPED_CURRENT_EXCEPTION", 
    "SoftException", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "doCall", 
    "isAsync", 
    "os", 
    "partial", 
    "types", 
    "wraps"
  ]
}

### adisp.AdispException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Logging and Diagnostics

### adisp.CLEAR_TRACE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### adisp.CallbackDispatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "call", 
    "callback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### adisp.CallbackDispatcher.call

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "adisp.CallbackDispatcher"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### adisp.CallbackDispatcher.callback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, single, arg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "adisp.CallbackDispatcher"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### adisp.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### adisp.LOG_WRAPPED_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (wrapperName, orgName, orgSource, orgLineno)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### adisp.SoftException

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

### adisp.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### adisp.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### adisp.doCall

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func, processor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### adisp.isAsync

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### adisp.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### adisp.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- adisp.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- adisp.AdispException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- adisp - **IMPORTS** -> types (Runtime module namespace reference)
- adisp.CallbackDispatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- adisp.CallbackDispatcher - **DECLARES_METHOD** -> adisp.CallbackDispatcher.callback (Runtime class dictionary)
- adisp.CallbackDispatcher - **DECLARES_METHOD** -> adisp.CallbackDispatcher.call (Runtime class dictionary)
- adisp - **IMPORTS** -> os (Runtime module namespace reference)
- adisp.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)