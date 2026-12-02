# account_helpers.AccountSyncData

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/account_helpers.AccountSyncData
- **Objects:** 51
- **Updated:** 2026-12-02 10:57:12

## Objects

### account_helpers.AccountSyncData

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/AccountSyncData.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "AccountCommands", 
    "AccountSyncData", 
    "BaseSyncDataCache", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "SimpleCache", 
    "SyncController", 
    "absolute_import", 
    "accountDataExtractPersistent", 
    "accountDataGetDiffForPersistent", 
    "accountDataMergePersistent", 
    "accountDataPersistentHash", 
    "isFullSyncDiff", 
    "partial", 
    "synchronizeDicts"
  ]
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.AccountSyncData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_AccountSyncData__clearPersistentCache", 
    "_AccountSyncData__getNextSyncID", 
    "_AccountSyncData__notifySubscribers", 
    "_AccountSyncData__onSyncComplete", 
    "_AccountSyncData__onSyncResponse", 
    "_AccountSyncData__savePersistentCache", 
    "_AccountSyncData__sendSyncRequest", 
    "_resynchronize", 
    "_synchronize", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "updatePersistentCache", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__clearPersistentCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__getNextSyncID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__notifySubscribers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__onSyncComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncID, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__onSyncResponse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__savePersistentCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__sendSyncRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqID, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### account_helpers.AccountSyncData.AccountSyncData._resynchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.AccountSyncData._synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.AccountSyncData.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.AccountSyncData.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.AccountSyncData.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.AccountSyncData.updatePersistentCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ext, isFullSync)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.AccountSyncData.waitForSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.AccountSyncData"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.BaseSyncDataCache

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

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.BaseSyncDataCache._itemsStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.AccountSyncData.BaseSyncDataCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.BaseSyncDataCache._onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.BaseSyncDataCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.BaseSyncDataCache._onGetItemsResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsType, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.BaseSyncDataCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.BaseSyncDataCache._synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.BaseSyncDataCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.BaseSyncDataCache.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.BaseSyncDataCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.BaseSyncDataCache.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsType, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.BaseSyncDataCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.BaseSyncDataCache.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.BaseSyncDataCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.BaseSyncDataCache.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.BaseSyncDataCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.BaseSyncDataCache.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.BaseSyncDataCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.BaseSyncDataCache.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.BaseSyncDataCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### account_helpers.AccountSyncData.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.SimpleCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_SimpleCache__load", 
    "clear", 
    "get", 
    "getAccount", 
    "getData", 
    "getDescr", 
    "getFileName", 
    "save", 
    "setAccount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.SimpleCache._SimpleCache__load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.SimpleCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.SimpleCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.SimpleCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.SimpleCache.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.SimpleCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.SimpleCache.getAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.SimpleCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.SimpleCache.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.SimpleCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.SimpleCache.getDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.SimpleCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.SimpleCache.getFileName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.SimpleCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.SimpleCache.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.SimpleCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.SimpleCache.setAccount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.SimpleCache"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.SyncController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SyncController__STREAM_ERRORS_LIMIT", 
    "_SyncController__onSyncResponse", 
    "_SyncController__onSyncStreamComplete", 
    "destroy", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### account_helpers.AccountSyncData.SyncController._SyncController__onSyncResponse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.SyncController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### account_helpers.AccountSyncData.SyncController._SyncController__onSyncStreamComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncID, isSuccess, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.SyncController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### account_helpers.AccountSyncData.SyncController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.SyncController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### account_helpers.AccountSyncData.SyncController.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.AccountSyncData.SyncController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### account_helpers.AccountSyncData.accountDataExtractPersistent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.accountDataGetDiffForPersistent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (diff)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.accountDataMergePersistent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.accountDataPersistentHash

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.isFullSyncDiff

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (diff)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### account_helpers.AccountSyncData.partial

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

### account_helpers.AccountSyncData.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- account_helpers.AccountSyncData.SimpleCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.AccountSyncData.SimpleCache - **DECLARES_METHOD** -> account_helpers.AccountSyncData.SimpleCache.getFileName (Runtime class dictionary)
- account_helpers.AccountSyncData.SimpleCache - **DECLARES_METHOD** -> account_helpers.AccountSyncData.SimpleCache.getData (Runtime class dictionary)
- account_helpers.AccountSyncData.SimpleCache - **DECLARES_METHOD** -> account_helpers.AccountSyncData.SimpleCache._SimpleCache__load (Runtime class dictionary)
- account_helpers.AccountSyncData.SimpleCache - **DECLARES_METHOD** -> account_helpers.AccountSyncData.SimpleCache.get (Runtime class dictionary)
- account_helpers.AccountSyncData.SimpleCache - **DECLARES_METHOD** -> account_helpers.AccountSyncData.SimpleCache.getAccount (Runtime class dictionary)
- account_helpers.AccountSyncData.SimpleCache - **DECLARES_METHOD** -> account_helpers.AccountSyncData.SimpleCache.clear (Runtime class dictionary)
- account_helpers.AccountSyncData.SimpleCache - **DECLARES_METHOD** -> account_helpers.AccountSyncData.SimpleCache.setAccount (Runtime class dictionary)
- account_helpers.AccountSyncData.SimpleCache - **DECLARES_METHOD** -> account_helpers.AccountSyncData.SimpleCache.getDescr (Runtime class dictionary)
- account_helpers.AccountSyncData.SimpleCache - **DECLARES_METHOD** -> account_helpers.AccountSyncData.SimpleCache.save (Runtime class dictionary)
- account_helpers.AccountSyncData.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.AccountSyncData.AccountSyncData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.AccountSyncData.AccountSyncData - **DECLARES_METHOD** -> account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__onSyncResponse (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData - **DECLARES_METHOD** -> account_helpers.AccountSyncData.AccountSyncData.waitForSync (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData - **DECLARES_METHOD** -> account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__notifySubscribers (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData - **DECLARES_METHOD** -> account_helpers.AccountSyncData.AccountSyncData.setAccount (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData - **DECLARES_METHOD** -> account_helpers.AccountSyncData.AccountSyncData.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData - **DECLARES_METHOD** -> account_helpers.AccountSyncData.AccountSyncData.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData - **DECLARES_METHOD** -> account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__clearPersistentCache (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData - **DECLARES_METHOD** -> account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__sendSyncRequest (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData - **DECLARES_METHOD** -> account_helpers.AccountSyncData.AccountSyncData._synchronize (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData - **DECLARES_METHOD** -> account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__onSyncComplete (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData - **DECLARES_METHOD** -> account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__getNextSyncID (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData - **DECLARES_METHOD** -> account_helpers.AccountSyncData.AccountSyncData._resynchronize (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData - **DECLARES_METHOD** -> account_helpers.AccountSyncData.AccountSyncData.updatePersistentCache (Runtime class dictionary)
- account_helpers.AccountSyncData.AccountSyncData - **DECLARES_METHOD** -> account_helpers.AccountSyncData.AccountSyncData._AccountSyncData__savePersistentCache (Runtime class dictionary)
- account_helpers.AccountSyncData - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.AccountSyncData.SyncController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.AccountSyncData.SyncController - **DECLARES_METHOD** -> account_helpers.AccountSyncData.SyncController.destroy (Runtime class dictionary)
- account_helpers.AccountSyncData.SyncController - **DECLARES_METHOD** -> account_helpers.AccountSyncData.SyncController._SyncController__onSyncStreamComplete (Runtime class dictionary)
- account_helpers.AccountSyncData.SyncController - **DECLARES_METHOD** -> account_helpers.AccountSyncData.SyncController._SyncController__onSyncResponse (Runtime class dictionary)
- account_helpers.AccountSyncData.SyncController - **DECLARES_METHOD** -> account_helpers.AccountSyncData.SyncController.request (Runtime class dictionary)
- account_helpers.AccountSyncData.BaseSyncDataCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.AccountSyncData.BaseSyncDataCache - **DECLARES_METHOD** -> account_helpers.AccountSyncData.BaseSyncDataCache.getItems (Runtime class dictionary)
- account_helpers.AccountSyncData.BaseSyncDataCache - **DECLARES_METHOD** -> account_helpers.AccountSyncData.BaseSyncDataCache._onGetCacheResponse (Runtime class dictionary)
- account_helpers.AccountSyncData.BaseSyncDataCache - **DECLARES_METHOD** -> account_helpers.AccountSyncData.BaseSyncDataCache.setAccount (Runtime class dictionary)
- account_helpers.AccountSyncData.BaseSyncDataCache - **DECLARES_METHOD** -> account_helpers.AccountSyncData.BaseSyncDataCache.synchronize (Runtime class dictionary)
- account_helpers.AccountSyncData.BaseSyncDataCache - **DECLARES_METHOD** -> account_helpers.AccountSyncData.BaseSyncDataCache.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.AccountSyncData.BaseSyncDataCache - **DECLARES_METHOD** -> account_helpers.AccountSyncData.BaseSyncDataCache.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.AccountSyncData.BaseSyncDataCache - **DECLARES_PROPERTY** -> account_helpers.AccountSyncData.BaseSyncDataCache._itemsStorage (Runtime property descriptor)
- account_helpers.AccountSyncData.BaseSyncDataCache - **DECLARES_METHOD** -> account_helpers.AccountSyncData.BaseSyncDataCache.getCache (Runtime class dictionary)
- account_helpers.AccountSyncData.BaseSyncDataCache - **DECLARES_METHOD** -> account_helpers.AccountSyncData.BaseSyncDataCache._synchronize (Runtime class dictionary)
- account_helpers.AccountSyncData.BaseSyncDataCache - **DECLARES_METHOD** -> account_helpers.AccountSyncData.BaseSyncDataCache._onGetItemsResponse (Runtime class dictionary)