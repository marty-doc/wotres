# items.components.path_builder

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/items.components.path_builder
- **Objects:** 5
- **Updated:** 2026-12-02 11:20:09

## Objects

### items.components.path_builder

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/components/path_builder.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_SEPARATOR", 
    "_chains", 
    "absolute_import", 
    "init", 
    "makeIndexes", 
    "makePath", 
    "pdc"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### items.components.path_builder._SEPARATOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### items.components.path_builder.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### items.components.path_builder.makeIndexes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### items.components.path_builder.makePath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*indexes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

## Relationships

- items.components.path_builder - **IMPORTS** -> persistent_data_cache_common (Runtime module namespace reference)