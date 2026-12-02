# bwpydevd

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/bwpydevd
- **Objects:** 13
- **Updated:** 2026-12-02 10:57:52

## Objects

### bwpydevd

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/bwpydevd.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BWConfig", 
    "BWConfigWrapper", 
    "BigWorld", 
    "HAS_BW_CONFIG", 
    "REPLACE_PATHS", 
    "ResMgr", 
    "absolute_import", 
    "bwActiveIde", 
    "bwPyDevDStarted", 
    "bwdebug", 
    "os", 
    "startDebug", 
    "startPyDevD", 
    "stopPyDevD", 
    "sys", 
    "threading"
  ]
}

### bwpydevd.BWConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "debugConfig", 
    "getSections", 
    "readBool", 
    "readInt", 
    "readString"
  ], 
  "bases": []
}

**Additional Topics:** Resources and Configuration

### bwpydevd.BWConfig.getSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "bwpydevd.BWConfig"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### bwpydevd.BWConfig.readBool

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bwpydevd.BWConfig"
}

**Additional Topics:** Resources and Configuration

### bwpydevd.BWConfig.readInt

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bwpydevd.BWConfig"
}

**Additional Topics:** Resources and Configuration

### bwpydevd.BWConfig.readString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "bwpydevd.BWConfig"
}

**Additional Topics:** Resources and Configuration

### bwpydevd.BWConfigWrapper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fn)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### bwpydevd.HAS_BW_CONFIG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Resources and Configuration

### bwpydevd.bwActiveIde

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

### bwpydevd.bwPyDevDStarted

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### bwpydevd.startDebug

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### bwpydevd.startPyDevD

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### bwpydevd.stopPyDevD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- bwpydevd - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- bwpydevd - **IMPORTS** -> sys (Runtime module namespace reference)
- bwpydevd - **IMPORTS** -> threading (Runtime module namespace reference)
- bwpydevd.BWConfig - **DECLARES_METHOD** -> bwpydevd.BWConfig.getSections (Runtime class dictionary)
- bwpydevd.BWConfig - **DECLARES_METHOD** -> bwpydevd.BWConfig.readInt (Runtime class dictionary)
- bwpydevd.BWConfig - **DECLARES_METHOD** -> bwpydevd.BWConfig.readBool (Runtime class dictionary)
- bwpydevd.BWConfig - **DECLARES_METHOD** -> bwpydevd.BWConfig.readString (Runtime class dictionary)
- bwpydevd - **IMPORTS** -> bwdebug (Runtime module namespace reference)
- bwpydevd - **IMPORTS** -> os (Runtime module namespace reference)
- bwpydevd - **IMPORTS** -> BigWorld (Runtime module namespace reference)