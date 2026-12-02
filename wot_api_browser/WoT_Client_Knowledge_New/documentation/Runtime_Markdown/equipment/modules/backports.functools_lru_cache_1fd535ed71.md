# backports.functools_lru_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/backports.functools_lru_cache
- **Objects:** 15
- **Updated:** 2026-12-02 10:57:28

## Objects

### backports.functools_lru_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/backports.functools-lru-cache-1.6.4/backports/functools_lru_cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "RLock", 
    "_CacheInfo", 
    "_HashedSeq", 
    "_make_key", 
    "absolute_import", 
    "functools", 
    "lru_cache", 
    "namedtuple", 
    "update_wrapper"
  ]
}

### backports.functools_lru_cache.RLock

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### backports.functools_lru_cache._CacheInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_CacheInfo(hits, misses, maxsize, currsize)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "currsize", 
    "hits", 
    "maxsize", 
    "misses"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### backports.functools_lru_cache._CacheInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "backports.functools_lru_cache._CacheInfo"
}

### backports.functools_lru_cache._CacheInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _CacheInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "backports.functools_lru_cache._CacheInfo"
}

### backports.functools_lru_cache._CacheInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _CacheInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "backports.functools_lru_cache._CacheInfo"
}

### backports.functools_lru_cache._CacheInfo.currsize

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "backports.functools_lru_cache._CacheInfo"
}

### backports.functools_lru_cache._CacheInfo.hits

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "backports.functools_lru_cache._CacheInfo"
}

### backports.functools_lru_cache._CacheInfo.maxsize

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "backports.functools_lru_cache._CacheInfo"
}

### backports.functools_lru_cache._CacheInfo.misses

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "backports.functools_lru_cache._CacheInfo"
}

### backports.functools_lru_cache._HashedSeq

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "hashvalue"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### backports.functools_lru_cache._make_key

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### backports.functools_lru_cache.lru_cache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (maxsize=100, typed=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### backports.functools_lru_cache.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### backports.functools_lru_cache.update_wrapper

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- backports.functools_lru_cache._CacheInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- backports.functools_lru_cache._CacheInfo - **DECLARES_METHOD** -> backports.functools_lru_cache._CacheInfo._make (Runtime class dictionary)
- backports.functools_lru_cache._CacheInfo - **DECLARES_METHOD** -> backports.functools_lru_cache._CacheInfo._replace (Runtime class dictionary)
- backports.functools_lru_cache._CacheInfo - **DECLARES_PROPERTY** -> backports.functools_lru_cache._CacheInfo.currsize (Runtime property descriptor)
- backports.functools_lru_cache._CacheInfo - **DECLARES_METHOD** -> backports.functools_lru_cache._CacheInfo._asdict (Runtime class dictionary)
- backports.functools_lru_cache._CacheInfo - **DECLARES_PROPERTY** -> backports.functools_lru_cache._CacheInfo.hits (Runtime property descriptor)
- backports.functools_lru_cache._CacheInfo - **DECLARES_PROPERTY** -> backports.functools_lru_cache._CacheInfo.maxsize (Runtime property descriptor)
- backports.functools_lru_cache._CacheInfo - **DECLARES_PROPERTY** -> backports.functools_lru_cache._CacheInfo.misses (Runtime property descriptor)
- backports.functools_lru_cache - **IMPORTS** -> functools (Runtime module namespace reference)
- backports.functools_lru_cache._HashedSeq - **INHERITS** -> __builtin__.list (Runtime class __bases__)