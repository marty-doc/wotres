# items.stun

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.stun
- **Objects:** 6
- **Updated:** 2026-12-02 11:20:17

## Objects

### items.stun

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/stun.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ResMgr", 
    "SoftException", 
    "_CONFIG_FILE", 
    "_validateValue1inf", 
    "_xml", 
    "absolute_import", 
    "g_cfg", 
    "init", 
    "readConfig"
  ]
}

### items.stun.SoftException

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

### items.stun._CONFIG_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/vehicles/common/stun.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration

### items.stun._validateValue1inf

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (keyName, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Security and Validation

### items.stun.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items.stun.readConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

## Relationships

- items.stun - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- items.stun - **IMPORTS** -> items._xml (Runtime module namespace reference)
- items.stun.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)