# dumbdbm

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dumbdbm
- **Objects:** 18
- **Updated:** 2026-12-02 10:58:55

## Objects

### dumbdbm

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/dumbdbm.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "UserDict", 
    "_BLOCKSIZE", 
    "_Database", 
    "_open", 
    "_os", 
    "error", 
    "open"
  ]
}

### dumbdbm._BLOCKSIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

512

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### dumbdbm._Database

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_addkey", 
    "_addval", 
    "_chmod", 
    "_commit", 
    "_open", 
    "_os", 
    "_setval", 
    "_update", 
    "close", 
    "has_key", 
    "iterkeys", 
    "keys", 
    "sync"
  ], 
  "bases": [
    "UserDict.DictMixin"
  ]
}

### dumbdbm._Database._addkey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, pos_and_siz_pair)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dumbdbm._Database"
}

### dumbdbm._Database._addval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, val)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dumbdbm._Database"
}

### dumbdbm._Database._chmod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, file)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dumbdbm._Database"
}

### dumbdbm._Database._commit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dumbdbm._Database"
}

### dumbdbm._Database._open

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

open(name[, mode[, buffering]]) -> file object

Open a file using the file() type, returns a file object.  This is the
preferred way to open a file.  See file.__doc__ for further information.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dumbdbm._Database"
}

**Additional Topics:** Battle Modes and Scenarios

### dumbdbm._Database._setval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos, val)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dumbdbm._Database"
}

### dumbdbm._Database._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dumbdbm._Database"
}

### dumbdbm._Database.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dumbdbm._Database"
}

### dumbdbm._Database.has_key

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dumbdbm._Database"
}

### dumbdbm._Database.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dumbdbm._Database"
}

### dumbdbm._Database.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dumbdbm._Database"
}

### dumbdbm._Database.sync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dumbdbm._Database"
}

**Additional Topics:** Client-Server Communication

### dumbdbm._open

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

open(name[, mode[, buffering]]) -> file object

Open a file using the file() type, returns a file object.  This is the
preferred way to open a file.  See file.__doc__ for further information.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios

### dumbdbm.error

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

### dumbdbm.open

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- dumbdbm - **IMPORTS** -> os (Runtime module namespace reference)
- dumbdbm - **IMPORTS** -> UserDict (Runtime module namespace reference)
- dumbdbm.error - **INHERITS** -> exceptions.EnvironmentError (Runtime class __bases__)
- dumbdbm._Database - **INHERITS** -> UserDict.DictMixin (Runtime class __bases__)
- dumbdbm._Database - **DECLARES_METHOD** -> dumbdbm._Database._update (Runtime class dictionary)
- dumbdbm._Database - **DECLARES_METHOD** -> dumbdbm._Database.keys (Runtime class dictionary)
- dumbdbm._Database - **DECLARES_METHOD** -> dumbdbm._Database._setval (Runtime class dictionary)
- dumbdbm._Database - **DECLARES_METHOD** -> dumbdbm._Database.sync (Runtime class dictionary)
- dumbdbm._Database - **DECLARES_METHOD** -> dumbdbm._Database._open (Runtime class dictionary)
- dumbdbm._Database - **DECLARES_METHOD** -> dumbdbm._Database.has_key (Runtime class dictionary)
- dumbdbm._Database - **DECLARES_METHOD** -> dumbdbm._Database._addval (Runtime class dictionary)
- dumbdbm._Database - **DECLARES_METHOD** -> dumbdbm._Database._chmod (Runtime class dictionary)
- dumbdbm._Database - **DECLARES_METHOD** -> dumbdbm._Database.close (Runtime class dictionary)
- dumbdbm._Database - **DECLARES_METHOD** -> dumbdbm._Database._commit (Runtime class dictionary)
- dumbdbm._Database - **DECLARES_METHOD** -> dumbdbm._Database.iterkeys (Runtime class dictionary)
- dumbdbm._Database - **DECLARES_METHOD** -> dumbdbm._Database._addkey (Runtime class dictionary)