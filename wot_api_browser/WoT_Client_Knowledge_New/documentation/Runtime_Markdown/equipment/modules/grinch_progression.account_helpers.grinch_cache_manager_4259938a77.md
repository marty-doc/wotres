# grinch_progression.account_helpers.grinch_cache_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch_progression.account_helpers.grinch_cache_manager
- **Objects:** 18
- **Updated:** 2026-12-02 11:00:34

## Objects

### grinch_progression.account_helpers.grinch_cache_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/client/grinch_progression/account_helpers/grinch_cache_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "GrinchCacheManager", 
    "PDATA_KEY", 
    "_SyncDataKeys", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "synchronizeDicts", 
    "typing"
  ]
}

**Additional Topics:** Progression and Economy

### grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy

### grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER"
}

**Additional Topics:** Progression and Economy

### grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER"
}

**Additional Topics:** Progression and Economy

### grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER"
}

**Additional Topics:** Progression and Economy

### grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER"
}

**Additional Topics:** Progression and Economy

### grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER"
}

**Additional Topics:** Progression and Economy

### grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER"
}

**Additional Topics:** Progression and Economy

### grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getProgression", 
    "isChapterStepClaimed", 
    "isStepClaimed", 
    "onDisconnected", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy

### grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager.getProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager"
}

**Additional Topics:** Progression and Economy

### grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager.isChapterStepClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterDataInt, stepId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager"
}

**Additional Topics:** Progression and Economy

### grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager.isStepClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, stepId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager"
}

**Additional Topics:** Progression and Economy

### grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager"
}

**Additional Topics:** Progression and Economy

### grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager"
}

**Additional Topics:** Client-Server Communication, Progression and Economy

### grinch_progression.account_helpers.grinch_cache_manager.PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

grinchProgression

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy

### grinch_progression.account_helpers.grinch_cache_manager._SyncDataKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Client-Server Communication, Progression and Economy

### grinch_progression.account_helpers.grinch_cache_manager._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics, Progression and Economy

### grinch_progression.account_helpers.grinch_cache_manager.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Progression and Economy

## Relationships

- grinch_progression.account_helpers.grinch_cache_manager - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER - **DECLARES_METHOD** -> grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER - **DECLARES_METHOD** -> grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER - **DECLARES_METHOD** -> grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER.getIterator (Runtime class dictionary)
- grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER - **DECLARES_METHOD** -> grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER.hasValue (Runtime class dictionary)
- grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER - **DECLARES_METHOD** -> grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER.ALL (Runtime class dictionary)
- grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER - **DECLARES_METHOD** -> grinch_progression.account_helpers.grinch_cache_manager.CONST_CONTAINER.hasKey (Runtime class dictionary)
- grinch_progression.account_helpers.grinch_cache_manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch_progression.account_helpers.grinch_cache_manager._SyncDataKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager - **DECLARES_METHOD** -> grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager.isStepClaimed (Runtime class dictionary)
- grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager - **DECLARES_METHOD** -> grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager.synchronize (Runtime class dictionary)
- grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager - **DECLARES_METHOD** -> grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager.onDisconnected (Runtime class dictionary)
- grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager - **DECLARES_METHOD** -> grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager.isChapterStepClaimed (Runtime class dictionary)
- grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager - **DECLARES_METHOD** -> grinch_progression.account_helpers.grinch_cache_manager.GrinchCacheManager.getProgression (Runtime class dictionary)
- grinch_progression.account_helpers.grinch_cache_manager - **IMPORTS** -> typing (Runtime module namespace reference)