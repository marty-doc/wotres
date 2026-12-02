# account_helpers.battle_pass

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/account_helpers.battle_pass
- **Objects:** 16
- **Updated:** 2026-12-02 10:57:13

## Objects

### account_helpers.battle_pass

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/battle_pass.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AccountCommands", 
    "BATTLE_PASS_PDATA_KEY", 
    "BattlePassManager", 
    "_handleNonPlayerIgnoreState", 
    "_logger", 
    "_makeProxy", 
    "absolute_import", 
    "getargspec", 
    "logging", 
    "partial", 
    "synchronizeDicts", 
    "wraps"
  ]
}

**Additional Topics:** Equipment and Consumables

### account_helpers.battle_pass.BATTLE_PASS_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battlePass

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.battle_pass.BattlePassManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattlePassManager__onGetCacheResponse", 
    "activateChapter", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### account_helpers.battle_pass.BattlePassManager._BattlePassManager__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.battle_pass.BattlePassManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### account_helpers.battle_pass.BattlePassManager.activateChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.battle_pass.BattlePassManager"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.battle_pass.BattlePassManager.getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.battle_pass.BattlePassManager"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.battle_pass.BattlePassManager.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.battle_pass.BattlePassManager"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.battle_pass.BattlePassManager.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.battle_pass.BattlePassManager"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.battle_pass.BattlePassManager.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.battle_pass.BattlePassManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### account_helpers.battle_pass._handleNonPlayerIgnoreState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### account_helpers.battle_pass._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### account_helpers.battle_pass._makeProxy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### account_helpers.battle_pass.getargspec

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### account_helpers.battle_pass.partial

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

**Additional Topics:** Equipment and Consumables

### account_helpers.battle_pass.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### account_helpers.battle_pass.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- account_helpers.battle_pass - **IMPORTS** -> logging (Runtime module namespace reference)
- account_helpers.battle_pass.BattlePassManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.battle_pass.BattlePassManager - **DECLARES_METHOD** -> account_helpers.battle_pass.BattlePassManager.activateChapter (Runtime class dictionary)
- account_helpers.battle_pass.BattlePassManager - **DECLARES_METHOD** -> account_helpers.battle_pass.BattlePassManager.synchronize (Runtime class dictionary)
- account_helpers.battle_pass.BattlePassManager - **DECLARES_METHOD** -> account_helpers.battle_pass.BattlePassManager.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.battle_pass.BattlePassManager - **DECLARES_METHOD** -> account_helpers.battle_pass.BattlePassManager.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.battle_pass.BattlePassManager - **DECLARES_METHOD** -> account_helpers.battle_pass.BattlePassManager.getCache (Runtime class dictionary)
- account_helpers.battle_pass.BattlePassManager - **DECLARES_METHOD** -> account_helpers.battle_pass.BattlePassManager._BattlePassManager__onGetCacheResponse (Runtime class dictionary)
- account_helpers.battle_pass - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.battle_pass - **EXPOSES_RUNTIME_INSTANCE** -> logging.RootLogger (Instance found in module global namespace)
- account_helpers.battle_pass.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)