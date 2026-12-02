# account_helpers.festivity_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.festivity_manager
- **Objects:** 16
- **Updated:** 2026-12-02 10:57:14

## Objects

### account_helpers.festivity_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/festivity_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AccountCommands", 
    "FestivityManager", 
    "IFestivityFactory", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "partial", 
    "synchronizeDicts"
  ]
}

### account_helpers.festivity_manager.FestivityManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_FestivityManager__onGetCacheResponse", 
    "_FestivityManager__onGetResponse", 
    "_festivityFactory", 
    "get", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.festivity_manager.FestivityManager._FestivityManager__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.festivity_manager.FestivityManager"
}

**Additional Topics:** Client-Server Communication

### account_helpers.festivity_manager.FestivityManager._FestivityManager__onGetResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemName, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.festivity_manager.FestivityManager"
}

**Additional Topics:** Client-Server Communication

### account_helpers.festivity_manager.FestivityManager.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemName, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.festivity_manager.FestivityManager"
}

### account_helpers.festivity_manager.FestivityManager.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.festivity_manager.FestivityManager"
}

### account_helpers.festivity_manager.FestivityManager.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.festivity_manager.FestivityManager"
}

### account_helpers.festivity_manager.FestivityManager.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.festivity_manager.FestivityManager"
}

### account_helpers.festivity_manager.FestivityManager.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.festivity_manager.FestivityManager"
}

**Additional Topics:** Client-Server Communication

### account_helpers.festivity_manager.IFestivityFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getController", 
    "getProcessor", 
    "getRequester"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.festivity_manager.IFestivityFactory.getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.festivity_manager.IFestivityFactory"
}

**Additional Topics:** Entities and Components

### account_helpers.festivity_manager.IFestivityFactory.getProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.festivity_manager.IFestivityFactory"
}

**Additional Topics:** Platform and System Integration

### account_helpers.festivity_manager.IFestivityFactory.getRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.festivity_manager.IFestivityFactory"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### account_helpers.festivity_manager._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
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
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "logging.RootLogger"
}

**Additional Topics:** Logging and Diagnostics

### account_helpers.festivity_manager.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.festivity_manager.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

## Relationships

- account_helpers.festivity_manager - **IMPORTS** -> logging (Runtime module namespace reference)
- account_helpers.festivity_manager - **EXPOSES_RUNTIME_INSTANCE** -> logging.RootLogger (Instance found in module global namespace)
- account_helpers.festivity_manager - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.festivity_manager - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- account_helpers.festivity_manager.IFestivityFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.festivity_manager.IFestivityFactory - **DECLARES_METHOD** -> account_helpers.festivity_manager.IFestivityFactory.getProcessor (Runtime class dictionary)
- account_helpers.festivity_manager.IFestivityFactory - **DECLARES_METHOD** -> account_helpers.festivity_manager.IFestivityFactory.getController (Runtime class dictionary)
- account_helpers.festivity_manager.IFestivityFactory - **DECLARES_METHOD** -> account_helpers.festivity_manager.IFestivityFactory.getRequester (Runtime class dictionary)
- account_helpers.festivity_manager.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.festivity_manager.FestivityManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.festivity_manager.FestivityManager - **DECLARES_METHOD** -> account_helpers.festivity_manager.FestivityManager.get (Runtime class dictionary)
- account_helpers.festivity_manager.FestivityManager - **DECLARES_METHOD** -> account_helpers.festivity_manager.FestivityManager._FestivityManager__onGetCacheResponse (Runtime class dictionary)
- account_helpers.festivity_manager.FestivityManager - **DECLARES_METHOD** -> account_helpers.festivity_manager.FestivityManager.synchronize (Runtime class dictionary)
- account_helpers.festivity_manager.FestivityManager - **DECLARES_METHOD** -> account_helpers.festivity_manager.FestivityManager.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.festivity_manager.FestivityManager - **DECLARES_METHOD** -> account_helpers.festivity_manager.FestivityManager.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.festivity_manager.FestivityManager - **DECLARES_METHOD** -> account_helpers.festivity_manager.FestivityManager.getCache (Runtime class dictionary)
- account_helpers.festivity_manager.FestivityManager - **DECLARES_METHOD** -> account_helpers.festivity_manager.FestivityManager._FestivityManager__onGetResponse (Runtime class dictionary)