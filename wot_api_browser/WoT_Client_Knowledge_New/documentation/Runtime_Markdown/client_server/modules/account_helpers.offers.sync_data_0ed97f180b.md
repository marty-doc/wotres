# account_helpers.offers.sync_data

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/account_helpers.offers.sync_data
- **Objects:** 15
- **Updated:** 2026-12-02 10:57:15

## Objects

### account_helpers.offers.sync_data

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/offers/sync_data.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BaseSyncDataCache", 
    "OffersSyncData", 
    "absolute_import", 
    "synchronizeDicts"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.offers.sync_data.BaseSyncDataCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_itemsStorage", 
    "_onGetCacheResponse", 
    "_onGetItemsResponse", 
    "_synchronize", 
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

### account_helpers.offers.sync_data.BaseSyncDataCache._itemsStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.offers.sync_data.BaseSyncDataCache._onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.offers.sync_data.BaseSyncDataCache._onGetItemsResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsType, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.offers.sync_data.BaseSyncDataCache._synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.offers.sync_data.BaseSyncDataCache.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.offers.sync_data.BaseSyncDataCache.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsType, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.offers.sync_data.BaseSyncDataCache.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.offers.sync_data.BaseSyncDataCache.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.offers.sync_data.BaseSyncDataCache.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.offers.sync_data.BaseSyncDataCache.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.sync_data.BaseSyncDataCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.offers.sync_data.OffersSyncData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_synchronize"
  ], 
  "bases": [
    "account_helpers.AccountSyncData.BaseSyncDataCache"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.offers.sync_data.OffersSyncData._synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.sync_data.OffersSyncData"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### account_helpers.offers.sync_data.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

## Relationships

- account_helpers.offers.sync_data.OffersSyncData - **INHERITS** -> account_helpers.AccountSyncData.BaseSyncDataCache (Runtime class __bases__)
- account_helpers.offers.sync_data.OffersSyncData - **DECLARES_METHOD** -> account_helpers.offers.sync_data.OffersSyncData._synchronize (Runtime class dictionary)
- account_helpers.offers.sync_data.BaseSyncDataCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.offers.sync_data.BaseSyncDataCache - **DECLARES_METHOD** -> account_helpers.offers.sync_data.BaseSyncDataCache.getItems (Runtime class dictionary)
- account_helpers.offers.sync_data.BaseSyncDataCache - **DECLARES_METHOD** -> account_helpers.offers.sync_data.BaseSyncDataCache._onGetCacheResponse (Runtime class dictionary)
- account_helpers.offers.sync_data.BaseSyncDataCache - **DECLARES_METHOD** -> account_helpers.offers.sync_data.BaseSyncDataCache.setAccount (Runtime class dictionary)
- account_helpers.offers.sync_data.BaseSyncDataCache - **DECLARES_METHOD** -> account_helpers.offers.sync_data.BaseSyncDataCache.synchronize (Runtime class dictionary)
- account_helpers.offers.sync_data.BaseSyncDataCache - **DECLARES_METHOD** -> account_helpers.offers.sync_data.BaseSyncDataCache.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.offers.sync_data.BaseSyncDataCache - **DECLARES_METHOD** -> account_helpers.offers.sync_data.BaseSyncDataCache.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.offers.sync_data.BaseSyncDataCache - **DECLARES_PROPERTY** -> account_helpers.offers.sync_data.BaseSyncDataCache._itemsStorage (Runtime property descriptor)
- account_helpers.offers.sync_data.BaseSyncDataCache - **DECLARES_METHOD** -> account_helpers.offers.sync_data.BaseSyncDataCache.getCache (Runtime class dictionary)
- account_helpers.offers.sync_data.BaseSyncDataCache - **DECLARES_METHOD** -> account_helpers.offers.sync_data.BaseSyncDataCache._synchronize (Runtime class dictionary)
- account_helpers.offers.sync_data.BaseSyncDataCache - **DECLARES_METHOD** -> account_helpers.offers.sync_data.BaseSyncDataCache._onGetItemsResponse (Runtime class dictionary)