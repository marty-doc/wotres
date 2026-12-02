# helpers.log.hooks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.log.hooks
- **Objects:** 3
- **Updated:** 2026-12-02 11:18:18

## Objects

### helpers.log.hooks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/log/hooks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ResMgr", 
    "absolute_import", 
    "formatException", 
    "logging", 
    "setupUserExceptionHook", 
    "sys", 
    "traceback"
  ]
}

**Additional Topics:** Logging and Diagnostics

### helpers.log.hooks.formatException

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (excType, excValue, excTraceback)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### helpers.log.hooks.setupUserExceptionHook

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

## Relationships

- helpers.log.hooks - **IMPORTS** -> logging (Runtime module namespace reference)
- helpers.log.hooks - **IMPORTS** -> traceback (Runtime module namespace reference)
- helpers.log.hooks - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- helpers.log.hooks - **IMPORTS** -> sys (Runtime module namespace reference)