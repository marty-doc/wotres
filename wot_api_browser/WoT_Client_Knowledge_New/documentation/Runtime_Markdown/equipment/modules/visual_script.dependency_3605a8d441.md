# visual_script.dependency

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script.dependency
- **Objects:** 6
- **Updated:** 2026-12-02 11:23:33

## Objects

### visual_script.dependency

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/dependency.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "IS_VS_EDITOR", 
    "absolute_import", 
    "dependencyImporter", 
    "dependencyMocker", 
    "import_module", 
    "sys", 
    "typing", 
    "with_metaclass"
  ]
}

### visual_script.dependency.IS_VS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### visual_script.dependency.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.dependency.dependencyMocker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.dependency.import_module

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.dependency.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

## Relationships

- visual_script.dependency - **IMPORTS** -> sys (Runtime module namespace reference)
- visual_script.dependency - **IMPORTS** -> typing (Runtime module namespace reference)