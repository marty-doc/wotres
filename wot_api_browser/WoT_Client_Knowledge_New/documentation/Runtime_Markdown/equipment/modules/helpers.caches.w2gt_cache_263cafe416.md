# helpers.caches.w2gt_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.caches.w2gt_cache
- **Objects:** 19
- **Updated:** 2026-12-02 11:18:13

## Objects

### helpers.caches.w2gt_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/caches/w2gt_cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FileLocalCache", 
    "W2gtCache", 
    "absolute_import"
  ]
}

### helpers.caches.w2gt_cache.FileLocalCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_FileLocalCache__internal", 
    "_buildLocalCachePath", 
    "_getCache", 
    "_io", 
    "_ioEnabled", 
    "_onRead", 
    "_setCache", 
    "clear", 
    "onRead", 
    "read", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.caches.w2gt_cache.FileLocalCache._buildLocalCachePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.caches.w2gt_cache.FileLocalCache"
}

**Additional Topics:** File System and Packages

### helpers.caches.w2gt_cache.FileLocalCache._getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.caches.w2gt_cache.FileLocalCache"
}

### helpers.caches.w2gt_cache.FileLocalCache._onRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, src)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.caches.w2gt_cache.FileLocalCache"
}

### helpers.caches.w2gt_cache.FileLocalCache._setCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.caches.w2gt_cache.FileLocalCache"
}

### helpers.caches.w2gt_cache.FileLocalCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.caches.w2gt_cache.FileLocalCache"
}

### helpers.caches.w2gt_cache.FileLocalCache.read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.caches.w2gt_cache.FileLocalCache"
}

### helpers.caches.w2gt_cache.FileLocalCache.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.caches.w2gt_cache.FileLocalCache"
}

### helpers.caches.w2gt_cache.W2gtCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_PROGRESS", 
    "_VERSION", 
    "_getCache", 
    "_setCache", 
    "clear", 
    "get", 
    "getData", 
    "getProgress", 
    "isRequestSaved", 
    "saveProgress", 
    "saveRequest"
  ], 
  "bases": [
    "helpers.local_cache.FileLocalCache"
  ]
}

### helpers.caches.w2gt_cache.W2gtCache._getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.caches.w2gt_cache.W2gtCache"
}

### helpers.caches.w2gt_cache.W2gtCache._setCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.caches.w2gt_cache.W2gtCache"
}

### helpers.caches.w2gt_cache.W2gtCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.caches.w2gt_cache.W2gtCache"
}

### helpers.caches.w2gt_cache.W2gtCache.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.caches.w2gt_cache.W2gtCache"
}

### helpers.caches.w2gt_cache.W2gtCache.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.caches.w2gt_cache.W2gtCache"
}

### helpers.caches.w2gt_cache.W2gtCache.getProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, playerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.caches.w2gt_cache.W2gtCache"
}

### helpers.caches.w2gt_cache.W2gtCache.isRequestSaved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.caches.w2gt_cache.W2gtCache"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### helpers.caches.w2gt_cache.W2gtCache.saveProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, playerID, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.caches.w2gt_cache.W2gtCache"
}

### helpers.caches.w2gt_cache.W2gtCache.saveRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.caches.w2gt_cache.W2gtCache"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

## Relationships

- helpers.caches.w2gt_cache.FileLocalCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.caches.w2gt_cache.FileLocalCache - **DECLARES_METHOD** -> helpers.caches.w2gt_cache.FileLocalCache._onRead (Runtime class dictionary)
- helpers.caches.w2gt_cache.FileLocalCache - **DECLARES_METHOD** -> helpers.caches.w2gt_cache.FileLocalCache.read (Runtime class dictionary)
- helpers.caches.w2gt_cache.FileLocalCache - **DECLARES_METHOD** -> helpers.caches.w2gt_cache.FileLocalCache.clear (Runtime class dictionary)
- helpers.caches.w2gt_cache.FileLocalCache - **DECLARES_METHOD** -> helpers.caches.w2gt_cache.FileLocalCache.write (Runtime class dictionary)
- helpers.caches.w2gt_cache.FileLocalCache - **DECLARES_METHOD** -> helpers.caches.w2gt_cache.FileLocalCache._buildLocalCachePath (Runtime class dictionary)
- helpers.caches.w2gt_cache.FileLocalCache - **DECLARES_METHOD** -> helpers.caches.w2gt_cache.FileLocalCache._getCache (Runtime class dictionary)
- helpers.caches.w2gt_cache.FileLocalCache - **DECLARES_METHOD** -> helpers.caches.w2gt_cache.FileLocalCache._setCache (Runtime class dictionary)
- helpers.caches.w2gt_cache.W2gtCache - **INHERITS** -> helpers.local_cache.FileLocalCache (Runtime class __bases__)
- helpers.caches.w2gt_cache.W2gtCache - **DECLARES_METHOD** -> helpers.caches.w2gt_cache.W2gtCache.saveProgress (Runtime class dictionary)
- helpers.caches.w2gt_cache.W2gtCache - **DECLARES_METHOD** -> helpers.caches.w2gt_cache.W2gtCache.get (Runtime class dictionary)
- helpers.caches.w2gt_cache.W2gtCache - **DECLARES_METHOD** -> helpers.caches.w2gt_cache.W2gtCache.clear (Runtime class dictionary)
- helpers.caches.w2gt_cache.W2gtCache - **DECLARES_METHOD** -> helpers.caches.w2gt_cache.W2gtCache.getProgress (Runtime class dictionary)
- helpers.caches.w2gt_cache.W2gtCache - **DECLARES_METHOD** -> helpers.caches.w2gt_cache.W2gtCache._getCache (Runtime class dictionary)
- helpers.caches.w2gt_cache.W2gtCache - **DECLARES_METHOD** -> helpers.caches.w2gt_cache.W2gtCache.getData (Runtime class dictionary)
- helpers.caches.w2gt_cache.W2gtCache - **DECLARES_METHOD** -> helpers.caches.w2gt_cache.W2gtCache._setCache (Runtime class dictionary)
- helpers.caches.w2gt_cache.W2gtCache - **DECLARES_METHOD** -> helpers.caches.w2gt_cache.W2gtCache.isRequestSaved (Runtime class dictionary)
- helpers.caches.w2gt_cache.W2gtCache - **DECLARES_METHOD** -> helpers.caches.w2gt_cache.W2gtCache.saveRequest (Runtime class dictionary)