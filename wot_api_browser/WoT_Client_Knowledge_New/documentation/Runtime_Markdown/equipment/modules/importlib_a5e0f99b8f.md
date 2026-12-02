# importlib

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/importlib
- **Objects:** 3
- **Updated:** 2026-12-02 11:20:00

## Objects

### importlib

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/importlib/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_resolve_name", 
    "import_module", 
    "sys"
  ]
}

**Additional Topics:** Python API and Object Model

### importlib._resolve_name

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, package, level)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### importlib.import_module

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

## Relationships

- importlib - **IMPORTS** -> sys (Runtime module namespace reference)