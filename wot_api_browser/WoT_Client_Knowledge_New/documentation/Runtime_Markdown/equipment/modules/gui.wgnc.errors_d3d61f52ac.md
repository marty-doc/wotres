# gui.wgnc.errors

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgnc.errors
- **Objects:** 4
- **Updated:** 2026-12-02 11:18:03

## Objects

### gui.wgnc.errors

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgnc/errors.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ParseError", 
    "SoftException", 
    "ValidationError"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.errors.ParseError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** User Interface

### gui.wgnc.errors.SoftException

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.wgnc.errors.ValidationError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** User Interface, Security and Validation

## Relationships

- gui.wgnc.errors.ValidationError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.wgnc.errors.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.wgnc.errors.ParseError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)