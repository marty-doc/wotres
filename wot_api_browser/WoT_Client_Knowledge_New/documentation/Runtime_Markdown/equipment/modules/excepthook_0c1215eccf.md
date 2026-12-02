# excepthook

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/excepthook
- **Objects:** 15
- **Updated:** 2026-12-02 10:58:56

## Objects

### excepthook

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/excepthook.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "BigWorld", 
    "IS_BASEAPP", 
    "_ENABLE_EXTENDED_TRACEBACK", 
    "_LINE_LIMIT", 
    "_MAX_DEPTH", 
    "_MAX_OBJECT_SIZE", 
    "_SEQUENCE_TYPES", 
    "absolute_import", 
    "extendedTracebackAsList", 
    "extendedTracebackAsString", 
    "formatLocation", 
    "format_exception_only", 
    "getLocationFromCode", 
    "init", 
    "linecache", 
    "sys", 
    "viewitems", 
    "viewvalues", 
    "wraps"
  ]
}

### excepthook.IS_BASEAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine

### excepthook._ENABLE_EXTENDED_TRACEBACK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Logging and Diagnostics

### excepthook._LINE_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

25

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### excepthook._MAX_DEPTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### excepthook._MAX_OBJECT_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

16384

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### excepthook.extendedTracebackAsList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fileNameToTrim, wrapperName, orgName, exctype, value, traceback)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### excepthook.extendedTracebackAsString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fileNameToTrim, wrapperName, orgName, etype, value, tb)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### excepthook.formatLocation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filename, lineno, name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### excepthook.format_exception_only

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (etype, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### excepthook.getLocationFromCode

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### excepthook.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enableExtendedTraceBack, fileNameToTrim)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### excepthook.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### excepthook.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### excepthook.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- excepthook - **IMPORTS** -> sys (Runtime module namespace reference)
- excepthook - **IMPORTS** -> linecache (Runtime module namespace reference)
- excepthook - **IMPORTS** -> BigWorld (Runtime module namespace reference)