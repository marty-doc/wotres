# account_helpers.client_epic_meta_game

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/account_helpers.client_epic_meta_game
- **Objects:** 16
- **Updated:** 2026-12-02 10:57:14

## Objects

### account_helpers.client_epic_meta_game

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/client_epic_meta_game.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AccountCommands", 
    "ClientEpicMetaGame", 
    "LOG_DEBUG_DEV", 
    "absolute_import", 
    "partial", 
    "skipResponse", 
    "synchronizeDicts"
  ]
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_epic_meta_game.ClientEpicMetaGame

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_ClientEpicMetaGame__DATA_KEY", 
    "_ClientEpicMetaGame__onGetCacheResponse", 
    "_ClientEpicMetaGame__onGetResponse", 
    "becomeNonPlayerState", 
    "get", 
    "getCache", 
    "getStoredDiscount", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_epic_meta_game.ClientEpicMetaGame._ClientEpicMetaGame__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_epic_meta_game.ClientEpicMetaGame._ClientEpicMetaGame__onGetResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemName, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.becomeNonPlayerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemName, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.getStoredDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_epic_meta_game.ClientEpicMetaGame.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_epic_meta_game.ClientEpicMetaGame"
}

### account_helpers.client_epic_meta_game.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### account_helpers.client_epic_meta_game.partial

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

### account_helpers.client_epic_meta_game.skipResponse

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resultID, errorCode)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_epic_meta_game.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- account_helpers.client_epic_meta_game.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.client_epic_meta_game - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame - **DECLARES_METHOD** -> account_helpers.client_epic_meta_game.ClientEpicMetaGame._ClientEpicMetaGame__onGetCacheResponse (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame - **DECLARES_METHOD** -> account_helpers.client_epic_meta_game.ClientEpicMetaGame.getStoredDiscount (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame - **DECLARES_METHOD** -> account_helpers.client_epic_meta_game.ClientEpicMetaGame.get (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame - **DECLARES_METHOD** -> account_helpers.client_epic_meta_game.ClientEpicMetaGame.setAccount (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame - **DECLARES_METHOD** -> account_helpers.client_epic_meta_game.ClientEpicMetaGame.synchronize (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame - **DECLARES_METHOD** -> account_helpers.client_epic_meta_game.ClientEpicMetaGame.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame - **DECLARES_METHOD** -> account_helpers.client_epic_meta_game.ClientEpicMetaGame._ClientEpicMetaGame__onGetResponse (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame - **DECLARES_METHOD** -> account_helpers.client_epic_meta_game.ClientEpicMetaGame.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame - **DECLARES_PROPERTY** -> account_helpers.client_epic_meta_game.ClientEpicMetaGame.becomeNonPlayerState (Runtime property descriptor)
- account_helpers.client_epic_meta_game.ClientEpicMetaGame - **DECLARES_METHOD** -> account_helpers.client_epic_meta_game.ClientEpicMetaGame.getCache (Runtime class dictionary)