# items.common_extras

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.common_extras
- **Objects:** 6
- **Updated:** 2026-12-02 11:20:05

## Objects

### items.common_extras

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/common_extras.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "IS_BOT", 
    "IS_CLIENT", 
    "IS_EDITOR", 
    "_xml", 
    "absolute_import", 
    "collections", 
    "importClass", 
    "readExtras"
  ]
}

### items.common_extras.IS_BOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### items.common_extras.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication

### items.common_extras.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### items.common_extras.importClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (classPath, defaultMod)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.common_extras.readExtras

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName, defaultModName, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- items.common_extras - **IMPORTS** -> items._xml (Runtime module namespace reference)
- items.common_extras - **IMPORTS** -> collections (Runtime module namespace reference)