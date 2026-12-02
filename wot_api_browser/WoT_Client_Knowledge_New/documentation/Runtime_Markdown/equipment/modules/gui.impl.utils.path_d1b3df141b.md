# gui.impl.utils.path

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.utils.path
- **Objects:** 6
- **Updated:** 2026-12-02 11:14:19

## Objects

### gui.impl.utils.path

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/utils/path.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "GF_RES_PROTOCOL", 
    "_logger", 
    "absolute_import", 
    "basestring", 
    "getAbsoluteUrl", 
    "logging", 
    "normalizeGfImagePath", 
    "typing"
  ]
}

**Additional Topics:** File System and Packages, User Interface

### gui.impl.utils.path.GF_RES_PROTOCOL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CACHED_IMG", 
    "CAMO", 
    "IMG", 
    "PNUM", 
    "SWF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** File System and Packages, User Interface, Networking and Protocols

### gui.impl.utils.path._logger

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

**Additional Topics:** File System and Packages, User Interface, Logging and Diagnostics

### gui.impl.utils.path.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** File System and Packages, User Interface, Localization and Text

### gui.impl.utils.path.getAbsoluteUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, User Interface

### gui.impl.utils.path.normalizeGfImagePath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (imgPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, User Interface

## Relationships

- gui.impl.utils.path.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.utils.path - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.utils.path - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.utils.path - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.utils.path.GF_RES_PROTOCOL - **INHERITS** -> __builtin__.object (Runtime class __bases__)