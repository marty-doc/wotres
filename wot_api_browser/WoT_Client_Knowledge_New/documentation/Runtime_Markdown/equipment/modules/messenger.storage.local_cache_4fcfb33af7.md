# messenger.storage.local_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.storage.local_cache
- **Objects:** 60
- **Updated:** 2026-12-02 11:22:04

## Objects

### messenger.storage.local_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/storage/local_cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CryptIO", 
    "Event", 
    "FileLocalCache", 
    "ISettingsCache", 
    "PickleIO", 
    "RevCachedStorage", 
    "SimpleCachedStorage", 
    "StorageLocalCache", 
    "_MESSENGER_CACHE_DIR", 
    "_MESSENGER_CACHE_MAX_REV", 
    "_MESSENGER_CACHE_MIN_REV", 
    "_MESSENGER_CACHE_VERSION", 
    "_normalizeRev", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.CryptIO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_doRead", 
    "_doWrite"
  ], 
  "bases": [
    "helpers.local_cache.RedirectIO"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.CryptIO._doRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, src)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.CryptIO"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.CryptIO._doWrite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dst)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.CryptIO"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.FileLocalCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_FileLocalCache__internal", 
    "_buildLocalCachePath", 
    "_getCache", 
    "_io", 
    "_ioEnabled", 
    "_onRead", 
    "_setCache", 
    "clear", 
    "onRead", 
    "read", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.FileLocalCache._buildLocalCachePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.FileLocalCache"
}

**Additional Topics:** File System and Packages, Social Features and Communication

### messenger.storage.local_cache.FileLocalCache._getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.FileLocalCache"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.FileLocalCache._onRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, src)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.FileLocalCache"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.FileLocalCache._setCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.FileLocalCache"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.FileLocalCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.FileLocalCache"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.FileLocalCache.read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.FileLocalCache"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.FileLocalCache.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.FileLocalCache"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.ISettingsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "clear", 
    "delSettings", 
    "fini", 
    "getSectionSettings", 
    "getSetting", 
    "getVersion", 
    "init", 
    "isSynced", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "setSectionSettings", 
    "setSettings", 
    "setVersion", 
    "settings", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.storage.local_cache.ISettingsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.storage.local_cache.ISettingsCache.delSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.storage.local_cache.ISettingsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.storage.local_cache.ISettingsCache.getSectionSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Social Features and Communication

### messenger.storage.local_cache.ISettingsCache.getSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.storage.local_cache.ISettingsCache.getVersion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.storage.local_cache.ISettingsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.storage.local_cache.ISettingsCache.isSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.storage.local_cache.ISettingsCache.setSectionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Social Features and Communication

### messenger.storage.local_cache.ISettingsCache.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.storage.local_cache.ISettingsCache.setVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.storage.local_cache.ISettingsCache.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.storage.local_cache.ISettingsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.storage.local_cache.ISettingsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.storage.local_cache.ISettingsCache"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.storage.local_cache.PickleIO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_doRead", 
    "_doWrite"
  ], 
  "bases": [
    "helpers.local_cache.RedirectIO"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.PickleIO._doRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, src)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.PickleIO"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.PickleIO._doWrite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dst)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.PickleIO"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.RevCachedStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_RevCachedStorage__getServerRev", 
    "_RevCachedStorage__isRevRqSent", 
    "_RevCachedStorage__onSyncCompleted", 
    "_RevCachedStorage__record", 
    "_RevCachedStorage__reset", 
    "_RevCachedStorage__rev", 
    "_RevCachedStorage__setServerRev", 
    "_getServerRevKey", 
    "clear", 
    "init", 
    "makeRecordInCache", 
    "nextRev", 
    "restoreFromCache", 
    "settingsCache"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.RevCachedStorage._RevCachedStorage__getServerRev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.RevCachedStorage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.storage.local_cache.RevCachedStorage._RevCachedStorage__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.RevCachedStorage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.storage.local_cache.RevCachedStorage._RevCachedStorage__reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.RevCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.RevCachedStorage._RevCachedStorage__setServerRev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.RevCachedStorage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.storage.local_cache.RevCachedStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.RevCachedStorage"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.storage.local_cache.RevCachedStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.RevCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.RevCachedStorage.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.RevCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.RevCachedStorage.makeRecordInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.RevCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.RevCachedStorage.nextRev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.RevCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.RevCachedStorage.restoreFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.RevCachedStorage"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### messenger.storage.local_cache.SimpleCachedStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_getCachedData", 
    "_setCachedData", 
    "clear", 
    "init", 
    "makeRecordInCache", 
    "onRestoredFromCache", 
    "restoreFromCache", 
    "switch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.SimpleCachedStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.SimpleCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.SimpleCachedStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.SimpleCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.SimpleCachedStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.SimpleCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.SimpleCachedStorage.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.SimpleCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.SimpleCachedStorage.makeRecordInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.SimpleCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.SimpleCachedStorage.restoreFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.SimpleCachedStorage"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### messenger.storage.local_cache.SimpleCachedStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.SimpleCachedStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.StorageLocalCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_cache", 
    "_getCache", 
    "_setCache", 
    "addRecord", 
    "clear", 
    "popRecord"
  ], 
  "bases": [
    "helpers.local_cache.FileLocalCache"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.StorageLocalCache._getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.StorageLocalCache"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.StorageLocalCache._setCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.StorageLocalCache"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.StorageLocalCache.addRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.StorageLocalCache"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.StorageLocalCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.StorageLocalCache"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache.StorageLocalCache.popRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.storage.local_cache.StorageLocalCache"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache._MESSENGER_CACHE_DIR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

messenger_cache

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache._MESSENGER_CACHE_MAX_REV

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

32767

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache._MESSENGER_CACHE_MIN_REV

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache._MESSENGER_CACHE_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.storage.local_cache._normalizeRev

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rev)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.storage.local_cache.FileLocalCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.storage.local_cache.FileLocalCache - **DECLARES_METHOD** -> messenger.storage.local_cache.FileLocalCache._onRead (Runtime class dictionary)
- messenger.storage.local_cache.FileLocalCache - **DECLARES_METHOD** -> messenger.storage.local_cache.FileLocalCache.read (Runtime class dictionary)
- messenger.storage.local_cache.FileLocalCache - **DECLARES_METHOD** -> messenger.storage.local_cache.FileLocalCache.clear (Runtime class dictionary)
- messenger.storage.local_cache.FileLocalCache - **DECLARES_METHOD** -> messenger.storage.local_cache.FileLocalCache.write (Runtime class dictionary)
- messenger.storage.local_cache.FileLocalCache - **DECLARES_METHOD** -> messenger.storage.local_cache.FileLocalCache._buildLocalCachePath (Runtime class dictionary)
- messenger.storage.local_cache.FileLocalCache - **DECLARES_METHOD** -> messenger.storage.local_cache.FileLocalCache._getCache (Runtime class dictionary)
- messenger.storage.local_cache.FileLocalCache - **DECLARES_METHOD** -> messenger.storage.local_cache.FileLocalCache._setCache (Runtime class dictionary)
- messenger.storage.local_cache.StorageLocalCache - **INHERITS** -> helpers.local_cache.FileLocalCache (Runtime class __bases__)
- messenger.storage.local_cache.StorageLocalCache - **DECLARES_METHOD** -> messenger.storage.local_cache.StorageLocalCache.clear (Runtime class dictionary)
- messenger.storage.local_cache.StorageLocalCache - **DECLARES_METHOD** -> messenger.storage.local_cache.StorageLocalCache.popRecord (Runtime class dictionary)
- messenger.storage.local_cache.StorageLocalCache - **DECLARES_METHOD** -> messenger.storage.local_cache.StorageLocalCache._getCache (Runtime class dictionary)
- messenger.storage.local_cache.StorageLocalCache - **DECLARES_METHOD** -> messenger.storage.local_cache.StorageLocalCache._setCache (Runtime class dictionary)
- messenger.storage.local_cache.StorageLocalCache - **DECLARES_METHOD** -> messenger.storage.local_cache.StorageLocalCache.addRecord (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.storage.local_cache.ISettingsCache - **DECLARES_METHOD** -> messenger.storage.local_cache.ISettingsCache.setSettings (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache - **DECLARES_METHOD** -> messenger.storage.local_cache.ISettingsCache.update (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache - **DECLARES_METHOD** -> messenger.storage.local_cache.ISettingsCache.fini (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache - **DECLARES_METHOD** -> messenger.storage.local_cache.ISettingsCache.getVersion (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache - **DECLARES_METHOD** -> messenger.storage.local_cache.ISettingsCache.setVersion (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache - **DECLARES_PROPERTY** -> messenger.storage.local_cache.ISettingsCache.waitForSync (Runtime property descriptor)
- messenger.storage.local_cache.ISettingsCache - **DECLARES_PROPERTY** -> messenger.storage.local_cache.ISettingsCache.settings (Runtime property descriptor)
- messenger.storage.local_cache.ISettingsCache - **DECLARES_METHOD** -> messenger.storage.local_cache.ISettingsCache.clear (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache - **DECLARES_METHOD** -> messenger.storage.local_cache.ISettingsCache.setSectionSettings (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache - **DECLARES_METHOD** -> messenger.storage.local_cache.ISettingsCache.getSetting (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache - **DECLARES_METHOD** -> messenger.storage.local_cache.ISettingsCache.isSynced (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache - **DECLARES_METHOD** -> messenger.storage.local_cache.ISettingsCache.getSectionSettings (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache - **DECLARES_METHOD** -> messenger.storage.local_cache.ISettingsCache.init (Runtime class dictionary)
- messenger.storage.local_cache.ISettingsCache - **DECLARES_METHOD** -> messenger.storage.local_cache.ISettingsCache.delSettings (Runtime class dictionary)
- messenger.storage.local_cache - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- messenger.storage.local_cache.PickleIO - **INHERITS** -> helpers.local_cache.RedirectIO (Runtime class __bases__)
- messenger.storage.local_cache.PickleIO - **DECLARES_METHOD** -> messenger.storage.local_cache.PickleIO._doWrite (Runtime class dictionary)
- messenger.storage.local_cache.PickleIO - **DECLARES_METHOD** -> messenger.storage.local_cache.PickleIO._doRead (Runtime class dictionary)
- messenger.storage.local_cache.RevCachedStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.storage.local_cache.RevCachedStorage - **DECLARES_METHOD** -> messenger.storage.local_cache.RevCachedStorage._getServerRevKey (Runtime class dictionary)
- messenger.storage.local_cache.RevCachedStorage - **DECLARES_METHOD** -> messenger.storage.local_cache.RevCachedStorage._RevCachedStorage__onSyncCompleted (Runtime class dictionary)
- messenger.storage.local_cache.RevCachedStorage - **DECLARES_METHOD** -> messenger.storage.local_cache.RevCachedStorage.nextRev (Runtime class dictionary)
- messenger.storage.local_cache.RevCachedStorage - **DECLARES_METHOD** -> messenger.storage.local_cache.RevCachedStorage._RevCachedStorage__getServerRev (Runtime class dictionary)
- messenger.storage.local_cache.RevCachedStorage - **DECLARES_METHOD** -> messenger.storage.local_cache.RevCachedStorage._RevCachedStorage__setServerRev (Runtime class dictionary)
- messenger.storage.local_cache.RevCachedStorage - **DECLARES_METHOD** -> messenger.storage.local_cache.RevCachedStorage.makeRecordInCache (Runtime class dictionary)
- messenger.storage.local_cache.RevCachedStorage - **DECLARES_METHOD** -> messenger.storage.local_cache.RevCachedStorage.restoreFromCache (Runtime class dictionary)
- messenger.storage.local_cache.RevCachedStorage - **DECLARES_METHOD** -> messenger.storage.local_cache.RevCachedStorage.init (Runtime class dictionary)
- messenger.storage.local_cache.RevCachedStorage - **DECLARES_METHOD** -> messenger.storage.local_cache.RevCachedStorage._RevCachedStorage__reset (Runtime class dictionary)
- messenger.storage.local_cache.RevCachedStorage - **DECLARES_METHOD** -> messenger.storage.local_cache.RevCachedStorage.clear (Runtime class dictionary)
- messenger.storage.local_cache.CryptIO - **INHERITS** -> helpers.local_cache.RedirectIO (Runtime class __bases__)
- messenger.storage.local_cache.CryptIO - **DECLARES_METHOD** -> messenger.storage.local_cache.CryptIO._doWrite (Runtime class dictionary)
- messenger.storage.local_cache.CryptIO - **DECLARES_METHOD** -> messenger.storage.local_cache.CryptIO._doRead (Runtime class dictionary)
- messenger.storage.local_cache.SimpleCachedStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.storage.local_cache.SimpleCachedStorage - **DECLARES_METHOD** -> messenger.storage.local_cache.SimpleCachedStorage._setCachedData (Runtime class dictionary)
- messenger.storage.local_cache.SimpleCachedStorage - **DECLARES_METHOD** -> messenger.storage.local_cache.SimpleCachedStorage.clear (Runtime class dictionary)
- messenger.storage.local_cache.SimpleCachedStorage - **DECLARES_METHOD** -> messenger.storage.local_cache.SimpleCachedStorage.makeRecordInCache (Runtime class dictionary)
- messenger.storage.local_cache.SimpleCachedStorage - **DECLARES_METHOD** -> messenger.storage.local_cache.SimpleCachedStorage.restoreFromCache (Runtime class dictionary)
- messenger.storage.local_cache.SimpleCachedStorage - **DECLARES_METHOD** -> messenger.storage.local_cache.SimpleCachedStorage.init (Runtime class dictionary)
- messenger.storage.local_cache.SimpleCachedStorage - **DECLARES_METHOD** -> messenger.storage.local_cache.SimpleCachedStorage.switch (Runtime class dictionary)
- messenger.storage.local_cache.SimpleCachedStorage - **DECLARES_METHOD** -> messenger.storage.local_cache.SimpleCachedStorage._getCachedData (Runtime class dictionary)
- messenger.storage.local_cache - **IMPORTS** -> Event (Runtime module namespace reference)