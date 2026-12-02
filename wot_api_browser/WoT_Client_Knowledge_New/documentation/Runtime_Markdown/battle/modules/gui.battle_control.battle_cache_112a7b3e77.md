# gui.battle_control.battle_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.battle_cache
- **Objects:** 21
- **Updated:** 2026-12-02 11:03:56

## Objects

### gui.battle_control.battle_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/battle_cache/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BattleClientCache", 
    "BigWorld", 
    "IBattleClientCache", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "_CACHE_MAX_LENGTH", 
    "_RECORD_HEADER_FORMAT", 
    "_RECORD_HEADER_SIZE", 
    "absolute_import", 
    "cache_records", 
    "struct", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.battle_cache.BattleClientCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_packRecord", 
    "_unpackRecord", 
    "_unpackRecordHeader", 
    "clear", 
    "getRecord", 
    "load", 
    "save"
  ], 
  "bases": [
    "skeletons.gui.battle_session.IBattleClientCache"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.battle_cache.BattleClientCache._packRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.BattleClientCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.battle_cache.BattleClientCache._unpackRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, record, chunk)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.BattleClientCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.battle_cache.BattleClientCache._unpackRecordHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, offset, buf)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.BattleClientCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.battle_cache.BattleClientCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.BattleClientCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.battle_cache.BattleClientCache.getRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, recordClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.BattleClientCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.battle_cache.BattleClientCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.BattleClientCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.battle_cache.BattleClientCache.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.BattleClientCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.battle_cache.IBattleClientCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "getRecord", 
    "load", 
    "save"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.battle_cache.IBattleClientCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.IBattleClientCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.battle_cache.IBattleClientCache.getRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, recordClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.IBattleClientCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.battle_cache.IBattleClientCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.IBattleClientCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.battle_cache.IBattleClientCache.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.battle_cache.IBattleClientCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.battle_cache.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.battle_cache.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.battle_cache.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.battle_cache._CACHE_MAX_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4096

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.battle_cache._RECORD_HEADER_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

HH

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.battle_cache._RECORD_HEADER_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_control.battle_cache.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.battle_control.battle_cache.IBattleClientCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_cache.IBattleClientCache - **DECLARES_METHOD** -> gui.battle_control.battle_cache.IBattleClientCache.load (Runtime class dictionary)
- gui.battle_control.battle_cache.IBattleClientCache - **DECLARES_METHOD** -> gui.battle_control.battle_cache.IBattleClientCache.clear (Runtime class dictionary)
- gui.battle_control.battle_cache.IBattleClientCache - **DECLARES_METHOD** -> gui.battle_control.battle_cache.IBattleClientCache.save (Runtime class dictionary)
- gui.battle_control.battle_cache.IBattleClientCache - **DECLARES_METHOD** -> gui.battle_control.battle_cache.IBattleClientCache.getRecord (Runtime class dictionary)
- gui.battle_control.battle_cache - **IMPORTS** -> struct (Runtime module namespace reference)
- gui.battle_control.battle_cache - **IMPORTS** -> gui.battle_control.battle_cache.cache_records (Runtime module namespace reference)
- gui.battle_control.battle_cache.BattleClientCache - **INHERITS** -> skeletons.gui.battle_session.IBattleClientCache (Runtime class __bases__)
- gui.battle_control.battle_cache.BattleClientCache - **DECLARES_METHOD** -> gui.battle_control.battle_cache.BattleClientCache.load (Runtime class dictionary)
- gui.battle_control.battle_cache.BattleClientCache - **DECLARES_METHOD** -> gui.battle_control.battle_cache.BattleClientCache._unpackRecord (Runtime class dictionary)
- gui.battle_control.battle_cache.BattleClientCache - **DECLARES_METHOD** -> gui.battle_control.battle_cache.BattleClientCache.clear (Runtime class dictionary)
- gui.battle_control.battle_cache.BattleClientCache - **DECLARES_METHOD** -> gui.battle_control.battle_cache.BattleClientCache._unpackRecordHeader (Runtime class dictionary)
- gui.battle_control.battle_cache.BattleClientCache - **DECLARES_METHOD** -> gui.battle_control.battle_cache.BattleClientCache._packRecord (Runtime class dictionary)
- gui.battle_control.battle_cache.BattleClientCache - **DECLARES_METHOD** -> gui.battle_control.battle_cache.BattleClientCache.save (Runtime class dictionary)
- gui.battle_control.battle_cache.BattleClientCache - **DECLARES_METHOD** -> gui.battle_control.battle_cache.BattleClientCache.getRecord (Runtime class dictionary)
- gui.battle_control.battle_cache - **IMPORTS** -> BigWorld (Runtime module namespace reference)