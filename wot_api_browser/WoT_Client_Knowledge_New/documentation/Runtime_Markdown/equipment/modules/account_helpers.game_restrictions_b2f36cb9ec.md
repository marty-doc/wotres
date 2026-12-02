# account_helpers.game_restrictions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.game_restrictions
- **Objects:** 12
- **Updated:** 2026-12-02 10:57:14

## Objects

### account_helpers.game_restrictions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/game_restrictions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AccountCommands", 
    "GameRestrictions", 
    "_CACHE_DIFF_KEY", 
    "_GAME_RESTRICTIONS_KEY", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "partial", 
    "synchronizeDicts"
  ]
}

### account_helpers.game_restrictions.GameRestrictions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_GameRestrictions__onGetCacheResponse", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.game_restrictions.GameRestrictions._GameRestrictions__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.game_restrictions.GameRestrictions"
}

**Additional Topics:** Client-Server Communication

### account_helpers.game_restrictions.GameRestrictions.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.game_restrictions.GameRestrictions"
}

### account_helpers.game_restrictions.GameRestrictions.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.game_restrictions.GameRestrictions"
}

### account_helpers.game_restrictions.GameRestrictions.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.game_restrictions.GameRestrictions"
}

### account_helpers.game_restrictions.GameRestrictions.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.game_restrictions.GameRestrictions"
}

**Additional Topics:** Client-Server Communication

### account_helpers.game_restrictions._CACHE_DIFF_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

cache

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### account_helpers.game_restrictions._GAME_RESTRICTIONS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gameRestrictions

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### account_helpers.game_restrictions._logger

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

**Additional Topics:** Logging and Diagnostics

### account_helpers.game_restrictions.partial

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

### account_helpers.game_restrictions.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

## Relationships

- account_helpers.game_restrictions - **IMPORTS** -> logging (Runtime module namespace reference)
- account_helpers.game_restrictions.GameRestrictions - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.game_restrictions.GameRestrictions - **DECLARES_METHOD** -> account_helpers.game_restrictions.GameRestrictions.synchronize (Runtime class dictionary)
- account_helpers.game_restrictions.GameRestrictions - **DECLARES_METHOD** -> account_helpers.game_restrictions.GameRestrictions.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.game_restrictions.GameRestrictions - **DECLARES_METHOD** -> account_helpers.game_restrictions.GameRestrictions.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.game_restrictions.GameRestrictions - **DECLARES_METHOD** -> account_helpers.game_restrictions.GameRestrictions.getCache (Runtime class dictionary)
- account_helpers.game_restrictions.GameRestrictions - **DECLARES_METHOD** -> account_helpers.game_restrictions.GameRestrictions._GameRestrictions__onGetCacheResponse (Runtime class dictionary)
- account_helpers.game_restrictions - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.game_restrictions - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.game_restrictions.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)