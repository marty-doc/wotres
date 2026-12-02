# BWLogging

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/BWLogging
- **Objects:** 10
- **Updated:** 2026-12-02 10:56:43

## Objects

### BWLogging

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/BWLogging.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BWLogRedirectionHandler", 
    "BWLogger", 
    "BigWorld", 
    "_bwRedirectionHandler", 
    "absolute_import", 
    "getBwHandler", 
    "init", 
    "json", 
    "logLevelToBigWorldFunction", 
    "logging", 
    "sys"
  ]
}

**Additional Topics:** Logging and Diagnostics

### BWLogging.BWLogRedirectionHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "emit"
  ], 
  "bases": [
    "logging.Handler"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### BWLogging.BWLogRedirectionHandler.emit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWLogging.BWLogRedirectionHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### BWLogging.BWLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "HACK", 
    "NOTICE", 
    "TRACE", 
    "hack", 
    "notice", 
    "trace"
  ], 
  "bases": [
    "logging.Logger"
  ]
}

**Additional Topics:** Logging and Diagnostics

### BWLogging.BWLogger.hack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics

### BWLogging.BWLogger.notice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics

### BWLogging.BWLogger.trace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics

### BWLogging._bwRedirectionHandler

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "lock", 
      "type": "threading._RLock"
    }, 
    {
      "name": "_name", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "formatter", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogRedirectionHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### BWLogging.getBwHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### BWLogging.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

## Relationships

- BWLogging - **IMPORTS** -> logging (Runtime module namespace reference)
- BWLogging.BWLogRedirectionHandler - **INHERITS** -> logging.Handler (Runtime class __bases__)
- BWLogging.BWLogRedirectionHandler - **DECLARES_METHOD** -> BWLogging.BWLogRedirectionHandler.emit (Runtime class dictionary)
- BWLogging - **IMPORTS** -> sys (Runtime module namespace reference)
- BWLogging.BWLogger - **INHERITS** -> logging.Logger (Runtime class __bases__)
- BWLogging.BWLogger - **DECLARES_METHOD** -> BWLogging.BWLogger.trace (Runtime class dictionary)
- BWLogging.BWLogger - **DECLARES_METHOD** -> BWLogging.BWLogger.notice (Runtime class dictionary)
- BWLogging.BWLogger - **DECLARES_METHOD** -> BWLogging.BWLogger.hack (Runtime class dictionary)
- BWLogging - **IMPORTS** -> json (Runtime module namespace reference)
- BWLogging - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogRedirectionHandler (Instance found in module global namespace)
- BWLogging - **IMPORTS** -> BigWorld (Runtime module namespace reference)