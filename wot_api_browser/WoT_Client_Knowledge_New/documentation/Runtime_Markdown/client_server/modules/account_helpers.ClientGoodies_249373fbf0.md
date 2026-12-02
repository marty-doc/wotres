# account_helpers.ClientGoodies

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/account_helpers.ClientGoodies
- **Objects:** 12
- **Updated:** 2026-12-02 10:57:12

## Objects

### account_helpers.ClientGoodies

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/ClientGoodies.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AccountCommands", 
    "ClientGoodies", 
    "absolute_import", 
    "partial", 
    "synchronizeDicts"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.ClientGoodies.ClientGoodies

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ClientGoodies__onGetCacheResponse", 
    "_ClientGoodies__onGetItemsResponse", 
    "getCache", 
    "getItems", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.ClientGoodies.ClientGoodies._ClientGoodies__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.ClientGoodies.ClientGoodies"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.ClientGoodies.ClientGoodies._ClientGoodies__onGetItemsResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsType, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.ClientGoodies.ClientGoodies"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.ClientGoodies.ClientGoodies.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.ClientGoodies.ClientGoodies"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.ClientGoodies.ClientGoodies.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsType, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.ClientGoodies.ClientGoodies"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.ClientGoodies.ClientGoodies.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.ClientGoodies.ClientGoodies"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.ClientGoodies.ClientGoodies.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.ClientGoodies.ClientGoodies"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.ClientGoodies.ClientGoodies.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.ClientGoodies.ClientGoodies"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.ClientGoodies.ClientGoodies.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.ClientGoodies.ClientGoodies"
}

### account_helpers.ClientGoodies.partial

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

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.ClientGoodies.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- account_helpers.ClientGoodies - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.ClientGoodies.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.ClientGoodies.ClientGoodies - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.ClientGoodies.ClientGoodies - **DECLARES_METHOD** -> account_helpers.ClientGoodies.ClientGoodies.getItems (Runtime class dictionary)
- account_helpers.ClientGoodies.ClientGoodies - **DECLARES_METHOD** -> account_helpers.ClientGoodies.ClientGoodies._ClientGoodies__onGetCacheResponse (Runtime class dictionary)
- account_helpers.ClientGoodies.ClientGoodies - **DECLARES_METHOD** -> account_helpers.ClientGoodies.ClientGoodies.setAccount (Runtime class dictionary)
- account_helpers.ClientGoodies.ClientGoodies - **DECLARES_METHOD** -> account_helpers.ClientGoodies.ClientGoodies.synchronize (Runtime class dictionary)
- account_helpers.ClientGoodies.ClientGoodies - **DECLARES_METHOD** -> account_helpers.ClientGoodies.ClientGoodies.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.ClientGoodies.ClientGoodies - **DECLARES_METHOD** -> account_helpers.ClientGoodies.ClientGoodies.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.ClientGoodies.ClientGoodies - **DECLARES_METHOD** -> account_helpers.ClientGoodies.ClientGoodies._ClientGoodies__onGetItemsResponse (Runtime class dictionary)
- account_helpers.ClientGoodies.ClientGoodies - **DECLARES_METHOD** -> account_helpers.ClientGoodies.ClientGoodies.getCache (Runtime class dictionary)