# account_helpers.tokens

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.tokens
- **Objects:** 18
- **Updated:** 2026-12-02 10:57:17

## Objects

### account_helpers.tokens

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/tokens.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AccountCommands", 
    "Tokens", 
    "_getProxy", 
    "absolute_import", 
    "deprecated", 
    "partial", 
    "synchronizeDicts"
  ]
}

### account_helpers.tokens.Tokens

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_Tokens__onGetCacheResponse", 
    "acceptBoxRerollRewards", 
    "getCache", 
    "getInfoLootBox", 
    "getToken", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "openLootBox", 
    "rerollBox", 
    "resetLootBoxStatistics", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.tokens.Tokens._Tokens__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.tokens.Tokens"
}

**Additional Topics:** Client-Server Communication

### account_helpers.tokens.Tokens.acceptBoxRerollRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.tokens.Tokens"
}

**Additional Topics:** Progression and Economy

### account_helpers.tokens.Tokens.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.tokens.Tokens"
}

### account_helpers.tokens.Tokens.getInfoLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.tokens.Tokens"
}

### account_helpers.tokens.Tokens.getToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.tokens.Tokens"
}

### account_helpers.tokens.Tokens.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.tokens.Tokens"
}

### account_helpers.tokens.Tokens.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.tokens.Tokens"
}

### account_helpers.tokens.Tokens.openLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID, count, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.tokens.Tokens"
}

### account_helpers.tokens.Tokens.rerollBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.tokens.Tokens"
}

### account_helpers.tokens.Tokens.resetLootBoxStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.tokens.Tokens"
}

**Additional Topics:** Statistics and Analytics

### account_helpers.tokens.Tokens.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.tokens.Tokens"
}

### account_helpers.tokens.Tokens.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.tokens.Tokens"
}

**Additional Topics:** Client-Server Communication

### account_helpers.tokens._getProxy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.tokens.deprecated

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.tokens.partial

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

### account_helpers.tokens.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

## Relationships

- account_helpers.tokens.Tokens - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.tokens.Tokens - **DECLARES_METHOD** -> account_helpers.tokens.Tokens.getInfoLootBox (Runtime class dictionary)
- account_helpers.tokens.Tokens - **DECLARES_METHOD** -> account_helpers.tokens.Tokens.rerollBox (Runtime class dictionary)
- account_helpers.tokens.Tokens - **DECLARES_METHOD** -> account_helpers.tokens.Tokens.acceptBoxRerollRewards (Runtime class dictionary)
- account_helpers.tokens.Tokens - **DECLARES_METHOD** -> account_helpers.tokens.Tokens.resetLootBoxStatistics (Runtime class dictionary)
- account_helpers.tokens.Tokens - **DECLARES_METHOD** -> account_helpers.tokens.Tokens.openLootBox (Runtime class dictionary)
- account_helpers.tokens.Tokens - **DECLARES_METHOD** -> account_helpers.tokens.Tokens.setAccount (Runtime class dictionary)
- account_helpers.tokens.Tokens - **DECLARES_METHOD** -> account_helpers.tokens.Tokens.synchronize (Runtime class dictionary)
- account_helpers.tokens.Tokens - **DECLARES_METHOD** -> account_helpers.tokens.Tokens.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.tokens.Tokens - **DECLARES_METHOD** -> account_helpers.tokens.Tokens.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.tokens.Tokens - **DECLARES_METHOD** -> account_helpers.tokens.Tokens._Tokens__onGetCacheResponse (Runtime class dictionary)
- account_helpers.tokens.Tokens - **DECLARES_METHOD** -> account_helpers.tokens.Tokens.getCache (Runtime class dictionary)
- account_helpers.tokens.Tokens - **DECLARES_METHOD** -> account_helpers.tokens.Tokens.getToken (Runtime class dictionary)
- account_helpers.tokens.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.tokens - **IMPORTS** -> AccountCommands (Runtime module namespace reference)