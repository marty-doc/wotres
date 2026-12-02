# atexit

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/atexit
- **Objects:** 3
- **Updated:** 2026-12-02 10:57:26

## Objects

### atexit

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/atexit.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_exithandlers", 
    "_run_exitfuncs", 
    "register", 
    "sys"
  ]
}

### atexit._run_exitfuncs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### atexit.register

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func, *targs, **kargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- atexit - **IMPORTS** -> sys (Runtime module namespace reference)