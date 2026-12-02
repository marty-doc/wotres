# traceback

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/traceback
- **Objects:** 19
- **Updated:** 2026-12-02 11:23:06

## Objects

### traceback

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/traceback.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_format_final_exc_line", 
    "_print", 
    "_some_str", 
    "extract_stack", 
    "extract_tb", 
    "format_exc", 
    "format_exception", 
    "format_exception_only", 
    "format_list", 
    "format_stack", 
    "format_tb", 
    "linecache", 
    "print_exc", 
    "print_exception", 
    "print_last", 
    "print_list", 
    "print_stack", 
    "print_tb", 
    "sys", 
    "tb_lineno", 
    "types"
  ]
}

**Additional Topics:** Logging and Diagnostics

### traceback._format_final_exc_line

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (etype, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### traceback._print

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### traceback._some_str

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### traceback.extract_stack

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (f=, limit=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### traceback.extract_tb

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### traceback.format_exc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (limit=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### traceback.format_exception

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### traceback.format_exception_only

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (etype, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### traceback.format_list

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extracted_list)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### traceback.format_stack

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (f=, limit=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### traceback.format_tb

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### traceback.print_exc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (limit=, file=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### traceback.print_exception

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### traceback.print_last

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (limit=, file=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### traceback.print_list

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### traceback.print_stack

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (f=, limit=, file=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### traceback.print_tb

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### traceback.tb_lineno

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tb)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

## Relationships

- traceback - **IMPORTS** -> sys (Runtime module namespace reference)
- traceback - **IMPORTS** -> types (Runtime module namespace reference)
- traceback - **IMPORTS** -> linecache (Runtime module namespace reference)