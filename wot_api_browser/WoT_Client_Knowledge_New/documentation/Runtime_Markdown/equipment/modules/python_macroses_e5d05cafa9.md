# python_macroses

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/python_macroses
- **Objects:** 4
- **Updated:** 2026-12-02 11:22:32

## Objects

### python_macroses

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/python_macroses.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "LOG_ERROR", 
    "ResMgr", 
    "_MACROSES_XML", 
    "absolute_import", 
    "g_macroses", 
    "init"
  ]
}

### python_macroses.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### python_macroses._MACROSES_XML

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/python_macroses.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### python_macroses.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- python_macroses - **IMPORTS** -> ResMgr (Runtime module namespace reference)