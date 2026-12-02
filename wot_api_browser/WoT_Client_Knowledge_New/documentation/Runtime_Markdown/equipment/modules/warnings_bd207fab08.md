# warnings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/warnings
- **Objects:** 19
- **Updated:** 2026-12-02 11:23:38

## Objects

### warnings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/warnings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "WarningMessage", 
    "_OptionError", 
    "_getaction", 
    "_getcategory", 
    "_processoptions", 
    "_setoption", 
    "_show_warning", 
    "catch_warnings", 
    "default_action", 
    "defaultaction", 
    "filters", 
    "filterwarnings", 
    "formatwarning", 
    "linecache", 
    "once_registry", 
    "onceregistry", 
    "resetwarnings", 
    "showwarning", 
    "simplefilter", 
    "sys", 
    "types", 
    "warn", 
    "warn_explicit", 
    "warnpy3k"
  ]
}

**Additional Topics:** Logging and Diagnostics

### warnings.WarningMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_WARNING_DETAILS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics

### warnings._OptionError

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

### warnings._getaction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (action)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### warnings._getcategory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (category)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### warnings._processoptions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Platform and System Integration

### warnings._setoption

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### warnings._show_warning

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### warnings.catch_warnings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics

### warnings.default_action

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

default

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Logging and Diagnostics

### warnings.defaultaction

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

default

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Logging and Diagnostics

### warnings.filterwarnings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### warnings.formatwarning

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### warnings.resetwarnings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### warnings.showwarning

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### warnings.simplefilter

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### warnings.warn

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Issue a warning, or maybe ignore it or raise an exception.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### warnings.warn_explicit

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Low-level inferface to warnings functionality.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### warnings.warnpy3k

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

## Relationships

- warnings.WarningMessage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- warnings.catch_warnings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- warnings - **IMPORTS** -> sys (Runtime module namespace reference)
- warnings - **IMPORTS** -> types (Runtime module namespace reference)
- warnings - **IMPORTS** -> linecache (Runtime module namespace reference)
- warnings._OptionError - **INHERITS** -> exceptions.Exception (Runtime class __bases__)