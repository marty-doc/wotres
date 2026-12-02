# items.tankmen_cfg

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.tankmen_cfg
- **Objects:** 7
- **Updated:** 2026-12-02 11:20:18

## Objects

### items.tankmen_cfg

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/tankmen_cfg.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ITEM_DEFS_PATH", 
    "TYPE_CHECKING", 
    "_g_autoFillConfig", 
    "_g_loreConfig", 
    "absolute_import", 
    "getAutoFillConfig", 
    "getLoreConfig", 
    "skills_readers", 
    "tankmen_readers"
  ]
}

**Additional Topics:** Vehicles

### items.tankmen_cfg.ITEM_DEFS_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages, Vehicles

### items.tankmen_cfg.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Vehicles

### items.tankmen_cfg._g_autoFillConfig

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Resources and Configuration, Vehicles

### items.tankmen_cfg._g_loreConfig

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Resources and Configuration, Vehicles

### items.tankmen_cfg.getAutoFillConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Vehicles

### items.tankmen_cfg.getLoreConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Vehicles

## Relationships

- items.tankmen_cfg - **IMPORTS** -> items.readers.tankmen_readers (Runtime module namespace reference)
- items.tankmen_cfg - **IMPORTS** -> items.readers.skills_readers (Runtime module namespace reference)