# whichdb

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/whichdb
- **Objects:** 4
- **Updated:** 2026-12-02 11:23:49

## Objects

### whichdb

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/whichdb.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_dbmerror", 
    "dbm", 
    "os", 
    "struct", 
    "sys", 
    "whichdb"
  ]
}

### whichdb._dbmerror

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

I/O operation failed.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.EnvironmentError"
  ]
}

**Additional Topics:** Missions and Objectives

### whichdb.dbm

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### whichdb.whichdb

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filename)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- whichdb - **IMPORTS** -> sys (Runtime module namespace reference)
- whichdb - **IMPORTS** -> struct (Runtime module namespace reference)
- whichdb - **IMPORTS** -> os (Runtime module namespace reference)
- whichdb._dbmerror - **INHERITS** -> exceptions.EnvironmentError (Runtime class __bases__)