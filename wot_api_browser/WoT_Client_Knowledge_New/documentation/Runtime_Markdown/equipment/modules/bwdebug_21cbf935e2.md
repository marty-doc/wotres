# bwdebug

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/bwdebug
- **Objects:** 14
- **Updated:** 2026-12-02 10:57:51

## Objects

### bwdebug

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/bwdebug.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "CRITICAL_MSG", 
    "DEBUG_MSG", 
    "ERROR_MSG", 
    "HACK_MSG", 
    "INFO_MSG", 
    "NOTICE_MSG", 
    "TRACE_MSG", 
    "WARNING_MSG", 
    "_printMessage", 
    "absolute_import", 
    "defaultOutputMethod", 
    "getClassName", 
    "getOutputMethod", 
    "printPath", 
    "print_function", 
    "sys"
  ]
}

**Additional Topics:** Logging and Diagnostics

### bwdebug.CRITICAL_MSG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Logging and Diagnostics

### bwdebug.DEBUG_MSG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### bwdebug.ERROR_MSG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### bwdebug.HACK_MSG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### bwdebug.INFO_MSG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### bwdebug.NOTICE_MSG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### bwdebug.TRACE_MSG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### bwdebug.WARNING_MSG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### bwdebug._printMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outputMethod, args, printPathArg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### bwdebug.defaultOutputMethod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (category, message, metaData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### bwdebug.getClassName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (f)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### bwdebug.getOutputMethod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### bwdebug.printPath

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** File System and Packages, Logging and Diagnostics

## Relationships

- bwdebug - **IMPORTS** -> sys (Runtime module namespace reference)
- bwdebug - **IMPORTS** -> BigWorld (Runtime module namespace reference)