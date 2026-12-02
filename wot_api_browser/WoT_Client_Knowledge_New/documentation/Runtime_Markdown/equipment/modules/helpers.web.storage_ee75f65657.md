# helpers.web.storage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.web.storage
- **Objects:** 7
- **Updated:** 2026-12-02 11:18:22

## Objects

### helpers.web.storage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/web/storage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "IStorage"
  ]
}

### helpers.web.storage.IStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "add", 
    "close", 
    "getAll", 
    "isStored", 
    "remove"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.web.storage.IStorage.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, data, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.storage.IStorage"
}

### helpers.web.storage.IStorage.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.storage.IStorage"
}

### helpers.web.storage.IStorage.getAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.storage.IStorage"
}

### helpers.web.storage.IStorage.isStored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.storage.IStorage"
}

**Additional Topics:** Store and Purchases

### helpers.web.storage.IStorage.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.storage.IStorage"
}

## Relationships

- helpers.web.storage.IStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.web.storage.IStorage - **DECLARES_METHOD** -> helpers.web.storage.IStorage.isStored (Runtime class dictionary)
- helpers.web.storage.IStorage - **DECLARES_METHOD** -> helpers.web.storage.IStorage.close (Runtime class dictionary)
- helpers.web.storage.IStorage - **DECLARES_METHOD** -> helpers.web.storage.IStorage.getAll (Runtime class dictionary)
- helpers.web.storage.IStorage - **DECLARES_METHOD** -> helpers.web.storage.IStorage.add (Runtime class dictionary)
- helpers.web.storage.IStorage - **DECLARES_METHOD** -> helpers.web.storage.IStorage.remove (Runtime class dictionary)