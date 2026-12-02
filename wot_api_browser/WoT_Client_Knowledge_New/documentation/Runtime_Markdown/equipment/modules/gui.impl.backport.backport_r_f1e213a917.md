# gui.impl.backport.backport_r

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.backport.backport_r
- **Objects:** 9
- **Updated:** 2026-12-02 11:06:04

## Objects

### gui.impl.backport.backport_r

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/backport/backport_r.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "IS_DEVELOPMENT", 
    "_logger", 
    "absolute_import", 
    "image", 
    "layout", 
    "logging", 
    "msgid", 
    "ntext", 
    "sound", 
    "text", 
    "traceback", 
    "typing", 
    "wulf"
  ]
}

**Additional Topics:** User Interface

### gui.impl.backport.backport_r.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface

### gui.impl.backport.backport_r._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.impl.backport.backport_r.image

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.backport.backport_r.layout

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.backport.backport_r.msgid

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.backport.backport_r.ntext

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resId, n, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.backport.backport_r.sound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, User Interface

### gui.impl.backport.backport_r.text

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

## Relationships

- gui.impl.backport.backport_r - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.backport.backport_r - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.backport.backport_r - **IMPORTS** -> traceback (Runtime module namespace reference)
- gui.impl.backport.backport_r - **IMPORTS** -> frameworks.wulf (Runtime module namespace reference)
- gui.impl.backport.backport_r - **IMPORTS** -> typing (Runtime module namespace reference)