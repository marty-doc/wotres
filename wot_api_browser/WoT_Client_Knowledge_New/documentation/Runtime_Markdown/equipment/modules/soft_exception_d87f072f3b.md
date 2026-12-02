# soft_exception

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/soft_exception
- **Objects:** 3
- **Updated:** 2026-12-02 11:22:50

## Objects

### soft_exception

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/soft_exception.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DisabledServiceSoftException", 
    "SoftException"
  ]
}

**Additional Topics:** Logging and Diagnostics

### soft_exception.DisabledServiceSoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Logging and Diagnostics

### soft_exception.SoftException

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

## Relationships

- soft_exception.DisabledServiceSoftException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- soft_exception.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)