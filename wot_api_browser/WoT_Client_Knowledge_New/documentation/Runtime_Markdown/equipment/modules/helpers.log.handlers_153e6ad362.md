# helpers.log.handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.log.handlers
- **Objects:** 10
- **Updated:** 2026-12-02 11:18:18

## Objects

### helpers.log.handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/log/handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "FastStringIO", 
    "WotExtendedFormatter", 
    "WotFormatter", 
    "WotLogHandler", 
    "_LOG_LEVEL_2_BW_FUNCTION", 
    "absolute_import", 
    "closing", 
    "logging", 
    "print_function", 
    "sys", 
    "traceback", 
    "viewitems"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### helpers.log.handlers.FastStringIO

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

StringIO([s]) -- Return a StringIO-like stream for reading or writing

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### helpers.log.handlers.WotExtendedFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "formatException"
  ], 
  "bases": [
    "helpers.log.handlers.WotFormatter"
  ]
}

**Additional Topics:** Events and Handlers, Localization and Text, Logging and Diagnostics

### helpers.log.handlers.WotExtendedFormatter.formatException

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ei)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.log.handlers.WotExtendedFormatter"
}

**Additional Topics:** Logging and Diagnostics, Events and Handlers, Localization and Text

### helpers.log.handlers.WotFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "formatException"
  ], 
  "bases": [
    "logging.Formatter"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### helpers.log.handlers.WotFormatter.formatException

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ei)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.log.handlers.WotFormatter"
}

**Additional Topics:** Logging and Diagnostics, Events and Handlers

### helpers.log.handlers.WotLogHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "emit"
  ], 
  "bases": [
    "logging.Handler"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### helpers.log.handlers.WotLogHandler.emit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.log.handlers.WotLogHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### helpers.log.handlers.closing

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### helpers.log.handlers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Logging and Diagnostics

## Relationships

- helpers.log.handlers.WotExtendedFormatter - **INHERITS** -> helpers.log.handlers.WotFormatter (Runtime class __bases__)
- helpers.log.handlers.WotExtendedFormatter - **DECLARES_METHOD** -> helpers.log.handlers.WotExtendedFormatter.formatException (Runtime class dictionary)
- helpers.log.handlers - **IMPORTS** -> logging (Runtime module namespace reference)
- helpers.log.handlers - **IMPORTS** -> traceback (Runtime module namespace reference)
- helpers.log.handlers - **IMPORTS** -> sys (Runtime module namespace reference)
- helpers.log.handlers.WotFormatter - **INHERITS** -> logging.Formatter (Runtime class __bases__)
- helpers.log.handlers.WotFormatter - **DECLARES_METHOD** -> helpers.log.handlers.WotFormatter.formatException (Runtime class dictionary)
- helpers.log.handlers.closing - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.log.handlers - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- helpers.log.handlers.WotLogHandler - **INHERITS** -> logging.Handler (Runtime class __bases__)
- helpers.log.handlers.WotLogHandler - **DECLARES_METHOD** -> helpers.log.handlers.WotLogHandler.emit (Runtime class dictionary)