# serialization.exceptions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/serialization.exceptions
- **Objects:** 4
- **Updated:** 2026-12-02 11:22:43

## Objects

### serialization.exceptions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/serialization/exceptions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "FoundItemException", 
    "SerializationException", 
    "SoftException", 
    "absolute_import"
  ]
}

**Additional Topics:** Logging and Diagnostics

### serialization.exceptions.FoundItemException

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

**Additional Topics:** Logging and Diagnostics

### serialization.exceptions.SerializationException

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

**Additional Topics:** Logging and Diagnostics

### serialization.exceptions.SoftException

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

- serialization.exceptions.FoundItemException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- serialization.exceptions.SerializationException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- serialization.exceptions.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)