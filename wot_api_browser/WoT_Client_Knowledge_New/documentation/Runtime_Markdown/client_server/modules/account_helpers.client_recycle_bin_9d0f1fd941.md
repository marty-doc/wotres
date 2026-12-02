# account_helpers.client_recycle_bin

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/account_helpers.client_recycle_bin
- **Objects:** 13
- **Updated:** 2026-12-02 10:57:14

## Objects

### account_helpers.client_recycle_bin

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/client_recycle_bin.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AccountCommands", 
    "ClientRecycleBin", 
    "absolute_import", 
    "partial", 
    "synchronizeDicts"
  ]
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_recycle_bin.ClientRecycleBin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ClientRecycleBin__onGetCacheResponse", 
    "_ClientRecycleBin__onGetItemsResponse", 
    "getCache", 
    "getItems", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "restoreTankman", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_recycle_bin.ClientRecycleBin._ClientRecycleBin__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_recycle_bin.ClientRecycleBin"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_recycle_bin.ClientRecycleBin._ClientRecycleBin__onGetItemsResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsType, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_recycle_bin.ClientRecycleBin"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_recycle_bin.ClientRecycleBin.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_recycle_bin.ClientRecycleBin"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_recycle_bin.ClientRecycleBin.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsType, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_recycle_bin.ClientRecycleBin"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_recycle_bin.ClientRecycleBin.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_recycle_bin.ClientRecycleBin"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_recycle_bin.ClientRecycleBin.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_recycle_bin.ClientRecycleBin"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_recycle_bin.ClientRecycleBin.restoreTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanInvID, groupID, groupSize, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_recycle_bin.ClientRecycleBin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### account_helpers.client_recycle_bin.ClientRecycleBin.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_recycle_bin.ClientRecycleBin"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_recycle_bin.ClientRecycleBin.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_recycle_bin.ClientRecycleBin"
}

### account_helpers.client_recycle_bin.partial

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

### account_helpers.client_recycle_bin.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- account_helpers.client_recycle_bin - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.client_recycle_bin.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.client_recycle_bin.ClientRecycleBin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.client_recycle_bin.ClientRecycleBin - **DECLARES_METHOD** -> account_helpers.client_recycle_bin.ClientRecycleBin._ClientRecycleBin__onGetCacheResponse (Runtime class dictionary)
- account_helpers.client_recycle_bin.ClientRecycleBin - **DECLARES_METHOD** -> account_helpers.client_recycle_bin.ClientRecycleBin._ClientRecycleBin__onGetItemsResponse (Runtime class dictionary)
- account_helpers.client_recycle_bin.ClientRecycleBin - **DECLARES_METHOD** -> account_helpers.client_recycle_bin.ClientRecycleBin.getItems (Runtime class dictionary)
- account_helpers.client_recycle_bin.ClientRecycleBin - **DECLARES_METHOD** -> account_helpers.client_recycle_bin.ClientRecycleBin.setAccount (Runtime class dictionary)
- account_helpers.client_recycle_bin.ClientRecycleBin - **DECLARES_METHOD** -> account_helpers.client_recycle_bin.ClientRecycleBin.synchronize (Runtime class dictionary)
- account_helpers.client_recycle_bin.ClientRecycleBin - **DECLARES_METHOD** -> account_helpers.client_recycle_bin.ClientRecycleBin.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.client_recycle_bin.ClientRecycleBin - **DECLARES_METHOD** -> account_helpers.client_recycle_bin.ClientRecycleBin.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.client_recycle_bin.ClientRecycleBin - **DECLARES_METHOD** -> account_helpers.client_recycle_bin.ClientRecycleBin.getCache (Runtime class dictionary)
- account_helpers.client_recycle_bin.ClientRecycleBin - **DECLARES_METHOD** -> account_helpers.client_recycle_bin.ClientRecycleBin.restoreTankman (Runtime class dictionary)