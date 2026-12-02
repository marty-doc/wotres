# account_helpers.persistent_caches

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.persistent_caches
- **Objects:** 16
- **Updated:** 2026-12-02 10:57:15

## Objects

### account_helpers.persistent_caches

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/persistent_caches.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "SimpleCache", 
    "SoftException", 
    "absolute_import", 
    "base64compat", 
    "cacheFileName", 
    "constants", 
    "os", 
    "pickle", 
    "readFile", 
    "unicode_from_utf8", 
    "weakref", 
    "writeFile"
  ]
}

### account_helpers.persistent_caches.SimpleCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_SimpleCache__load", 
    "clear", 
    "get", 
    "getAccount", 
    "getData", 
    "getDescr", 
    "getFileName", 
    "save", 
    "setAccount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.persistent_caches.SimpleCache._SimpleCache__load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.persistent_caches.SimpleCache"
}

### account_helpers.persistent_caches.SimpleCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.persistent_caches.SimpleCache"
}

### account_helpers.persistent_caches.SimpleCache.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.persistent_caches.SimpleCache"
}

### account_helpers.persistent_caches.SimpleCache.getAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.persistent_caches.SimpleCache"
}

### account_helpers.persistent_caches.SimpleCache.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.persistent_caches.SimpleCache"
}

### account_helpers.persistent_caches.SimpleCache.getDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.persistent_caches.SimpleCache"
}

### account_helpers.persistent_caches.SimpleCache.getFileName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.persistent_caches.SimpleCache"
}

### account_helpers.persistent_caches.SimpleCache.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.persistent_caches.SimpleCache"
}

### account_helpers.persistent_caches.SimpleCache.setAccount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.persistent_caches.SimpleCache"
}

### account_helpers.persistent_caches.SoftException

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

### account_helpers.persistent_caches.cacheFileName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (account, cacheType, cacheName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.persistent_caches.readFile

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filename)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.persistent_caches.unicode_from_utf8

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### account_helpers.persistent_caches.writeFile

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filename, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- account_helpers.persistent_caches.SimpleCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.persistent_caches.SimpleCache - **DECLARES_METHOD** -> account_helpers.persistent_caches.SimpleCache.getFileName (Runtime class dictionary)
- account_helpers.persistent_caches.SimpleCache - **DECLARES_METHOD** -> account_helpers.persistent_caches.SimpleCache.getData (Runtime class dictionary)
- account_helpers.persistent_caches.SimpleCache - **DECLARES_METHOD** -> account_helpers.persistent_caches.SimpleCache._SimpleCache__load (Runtime class dictionary)
- account_helpers.persistent_caches.SimpleCache - **DECLARES_METHOD** -> account_helpers.persistent_caches.SimpleCache.get (Runtime class dictionary)
- account_helpers.persistent_caches.SimpleCache - **DECLARES_METHOD** -> account_helpers.persistent_caches.SimpleCache.getAccount (Runtime class dictionary)
- account_helpers.persistent_caches.SimpleCache - **DECLARES_METHOD** -> account_helpers.persistent_caches.SimpleCache.clear (Runtime class dictionary)
- account_helpers.persistent_caches.SimpleCache - **DECLARES_METHOD** -> account_helpers.persistent_caches.SimpleCache.setAccount (Runtime class dictionary)
- account_helpers.persistent_caches.SimpleCache - **DECLARES_METHOD** -> account_helpers.persistent_caches.SimpleCache.getDescr (Runtime class dictionary)
- account_helpers.persistent_caches.SimpleCache - **DECLARES_METHOD** -> account_helpers.persistent_caches.SimpleCache.save (Runtime class dictionary)
- account_helpers.persistent_caches - **IMPORTS** -> py2to3.compat.base64compat (Runtime module namespace reference)
- account_helpers.persistent_caches - **IMPORTS** -> os (Runtime module namespace reference)
- account_helpers.persistent_caches - **IMPORTS** -> weakref (Runtime module namespace reference)
- account_helpers.persistent_caches - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- account_helpers.persistent_caches.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- account_helpers.persistent_caches - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)
- account_helpers.persistent_caches - **IMPORTS** -> constants (Runtime module namespace reference)