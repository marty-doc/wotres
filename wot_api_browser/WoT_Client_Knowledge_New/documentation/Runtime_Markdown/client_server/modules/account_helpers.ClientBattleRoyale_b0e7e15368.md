# account_helpers.ClientBattleRoyale

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/account_helpers.ClientBattleRoyale
- **Objects:** 14
- **Updated:** 2026-12-02 10:57:12

## Objects

### account_helpers.ClientBattleRoyale

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/ClientBattleRoyale.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AccountCommands", 
    "ClientBattleRoyale", 
    "LOG_DEBUG_DEV", 
    "_skipResponse", 
    "absolute_import", 
    "partial", 
    "synchronizeDicts"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### account_helpers.ClientBattleRoyale.ClientBattleRoyale

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ClientBattleRoyale__DATA_KEY", 
    "_ClientBattleRoyale__onGetCacheResponse", 
    "_ClientBattleRoyale__onGetResponse", 
    "get", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### account_helpers.ClientBattleRoyale.ClientBattleRoyale._ClientBattleRoyale__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### account_helpers.ClientBattleRoyale.ClientBattleRoyale._ClientBattleRoyale__onGetResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemName, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### account_helpers.ClientBattleRoyale.ClientBattleRoyale.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemName, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### account_helpers.ClientBattleRoyale.ClientBattleRoyale.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### account_helpers.ClientBattleRoyale.ClientBattleRoyale.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### account_helpers.ClientBattleRoyale.ClientBattleRoyale.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### account_helpers.ClientBattleRoyale.ClientBattleRoyale.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### account_helpers.ClientBattleRoyale.ClientBattleRoyale.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.ClientBattleRoyale.ClientBattleRoyale"
}

### account_helpers.ClientBattleRoyale.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### account_helpers.ClientBattleRoyale._skipResponse

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resultID, errorCode)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### account_helpers.ClientBattleRoyale.partial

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### account_helpers.ClientBattleRoyale.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- account_helpers.ClientBattleRoyale.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.ClientBattleRoyale - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale - **DECLARES_METHOD** -> account_helpers.ClientBattleRoyale.ClientBattleRoyale._ClientBattleRoyale__onGetResponse (Runtime class dictionary)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale - **DECLARES_METHOD** -> account_helpers.ClientBattleRoyale.ClientBattleRoyale.get (Runtime class dictionary)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale - **DECLARES_METHOD** -> account_helpers.ClientBattleRoyale.ClientBattleRoyale._ClientBattleRoyale__onGetCacheResponse (Runtime class dictionary)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale - **DECLARES_METHOD** -> account_helpers.ClientBattleRoyale.ClientBattleRoyale.setAccount (Runtime class dictionary)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale - **DECLARES_METHOD** -> account_helpers.ClientBattleRoyale.ClientBattleRoyale.synchronize (Runtime class dictionary)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale - **DECLARES_METHOD** -> account_helpers.ClientBattleRoyale.ClientBattleRoyale.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale - **DECLARES_METHOD** -> account_helpers.ClientBattleRoyale.ClientBattleRoyale.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.ClientBattleRoyale.ClientBattleRoyale - **DECLARES_METHOD** -> account_helpers.ClientBattleRoyale.ClientBattleRoyale.getCache (Runtime class dictionary)