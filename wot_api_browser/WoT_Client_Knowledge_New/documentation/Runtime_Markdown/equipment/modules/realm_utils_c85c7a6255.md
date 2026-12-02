# realm_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/realm_utils
- **Objects:** 12
- **Updated:** 2026-12-02 11:22:33

## Objects

### realm_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/realm_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "CURRENT_REALM", 
    "IS_CLIENT", 
    "IS_EDITOR", 
    "REALMS", 
    "ResMgr", 
    "_ResMgrMeta", 
    "absolute_import", 
    "getRealmFilePath", 
    "isFileWithCurrentRealm", 
    "isFileWithRealm", 
    "rmgr", 
    "with_metaclass"
  ]
}

### realm_utils.CURRENT_REALM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

EU

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### realm_utils.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication

### realm_utils.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### realm_utils.ResMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### realm_utils.ResMgr.openSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "realm_utils.ResMgr"
}

**Additional Topics:** Resources and Configuration, File System and Packages, XML and Game Configuration

### realm_utils.ResMgr.purge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "realm_utils.ResMgr"
}

**Additional Topics:** Resources and Configuration

### realm_utils._ResMgrMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.type"
  ]
}

**Additional Topics:** Resources and Configuration

### realm_utils.getRealmFilePath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filepath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### realm_utils.isFileWithCurrentRealm

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fileName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### realm_utils.isFileWithRealm

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fileName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### realm_utils.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

## Relationships

- realm_utils.ResMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- realm_utils.ResMgr - **DECLARES_METHOD** -> realm_utils.ResMgr.purge (Runtime class dictionary)
- realm_utils.ResMgr - **DECLARES_METHOD** -> realm_utils.ResMgr.openSection (Runtime class dictionary)
- realm_utils - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- realm_utils._ResMgrMeta - **INHERITS** -> __builtin__.type (Runtime class __bases__)