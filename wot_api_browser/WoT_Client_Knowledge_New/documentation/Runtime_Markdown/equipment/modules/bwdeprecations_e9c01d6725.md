# bwdeprecations

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/bwdeprecations
- **Objects:** 3
- **Updated:** 2026-12-02 10:57:52

## Objects

### bwdeprecations

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/bwdeprecations.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "absolute_import", 
    "addDeprecatedAliasOf", 
    "deprecatedAlias", 
    "functools", 
    "warnings"
  ]
}

### bwdeprecations.addDeprecatedAliasOf

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (module, newname, oldname)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bwdeprecations.deprecatedAlias

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method, oldname)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- bwdeprecations - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- bwdeprecations - **IMPORTS** -> warnings (Runtime module namespace reference)
- bwdeprecations - **IMPORTS** -> functools (Runtime module namespace reference)