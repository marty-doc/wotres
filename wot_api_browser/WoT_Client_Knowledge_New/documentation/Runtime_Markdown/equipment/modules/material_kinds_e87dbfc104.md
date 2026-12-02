# material_kinds

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/material_kinds
- **Objects:** 8
- **Updated:** 2026-12-02 11:21:43

## Objects

### material_kinds

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/material_kinds.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "EFFECT_MATERIALS", 
    "EFFECT_MATERIAL_IDS_BY_NAMES", 
    "EFFECT_MATERIAL_INDEXES_BY_IDS", 
    "EFFECT_MATERIAL_INDEXES_BY_NAMES", 
    "EFFECT_MATERIAL_NAMES_BY_INDEXES", 
    "EFFECT_MATERIAL_PROPERTIES", 
    "IDS_BY_NAMES", 
    "NAMES_BY_IDS", 
    "NOT_GROUND_MATERIALS", 
    "ResMgr", 
    "SoftException", 
    "_EFFECT_MATERIALS_FILE", 
    "_MATERIAL_KINDS_FILE", 
    "_init", 
    "_raiseWrongXml", 
    "absolute_import", 
    "getWaterMatKind", 
    "intern"
  ]
}

**Additional Topics:** Graphics and Rendering

### material_kinds.SoftException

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

**Additional Topics:** Logging and Diagnostics, Graphics and Rendering

### material_kinds._EFFECT_MATERIALS_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

system/data/effect_materials.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Visual Effects, Graphics and Rendering

### material_kinds._MATERIAL_KINDS_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

system/data/material_kinds.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Graphics and Rendering

### material_kinds._init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Graphics and Rendering

### material_kinds._raiseWrongXml

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fileName, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Graphics and Rendering

### material_kinds.getWaterMatKind

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Maps and Environment, Graphics and Rendering

### material_kinds.intern

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Graphics and Rendering, Vehicle Physics and Movement

## Relationships

- material_kinds - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- material_kinds.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)