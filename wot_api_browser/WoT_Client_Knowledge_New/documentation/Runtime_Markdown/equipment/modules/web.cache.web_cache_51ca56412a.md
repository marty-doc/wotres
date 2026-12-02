# web.cache.web_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/web.cache.web_cache
- **Objects:** 98
- **Updated:** 2026-12-02 11:23:39

## Objects

### web.cache.web_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/cache/web_cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "ApplicationStorage", 
    "BaseExternalCache", 
    "BaseExternalCacheManager", 
    "BigWorld", 
    "CachePrefetchResult", 
    "CacheStates", 
    "Event", 
    "EventManager", 
    "IWebExternalCache", 
    "LOG_CURRENT_EXCEPTION", 
    "WebDownloader", 
    "WebExternalCache", 
    "_WORKERS_LIMIT", 
    "_logger", 
    "absolute_import", 
    "createManifestRecord", 
    "generateKey", 
    "hashlib", 
    "itertools", 
    "json", 
    "logging", 
    "os", 
    "parse", 
    "partial", 
    "safeCancelCallback", 
    "typing", 
    "viewitems"
  ]
}

### web.cache.web_cache.ApplicationStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "addApp", 
    "addAppFile", 
    "close", 
    "getApp", 
    "getAppFiles", 
    "getApps", 
    "isAppFileExist", 
    "isFileExist", 
    "load", 
    "removeApp", 
    "removeAppFile", 
    "restartWorker", 
    "rootDirPath", 
    "stopWorker", 
    "stopped"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.cache.web_cache.ApplicationStorage.addApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.ApplicationStorage"
}

### web.cache.web_cache.ApplicationStorage.addAppFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appName, key, data, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.ApplicationStorage"
}

### web.cache.web_cache.ApplicationStorage.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.ApplicationStorage"
}

### web.cache.web_cache.ApplicationStorage.getApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.ApplicationStorage"
}

### web.cache.web_cache.ApplicationStorage.getAppFiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.ApplicationStorage"
}

### web.cache.web_cache.ApplicationStorage.getApps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.ApplicationStorage"
}

### web.cache.web_cache.ApplicationStorage.isAppFileExist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appName, filename)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.ApplicationStorage"
}

### web.cache.web_cache.ApplicationStorage.isFileExist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filename)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.ApplicationStorage"
}

### web.cache.web_cache.ApplicationStorage.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.ApplicationStorage"
}

### web.cache.web_cache.ApplicationStorage.removeApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.ApplicationStorage"
}

### web.cache.web_cache.ApplicationStorage.removeAppFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appName, filename)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.ApplicationStorage"
}

### web.cache.web_cache.ApplicationStorage.restartWorker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.ApplicationStorage"
}

### web.cache.web_cache.ApplicationStorage.rootDirPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.cache.web_cache.ApplicationStorage"
}

**Additional Topics:** File System and Packages

### web.cache.web_cache.ApplicationStorage.stopWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.ApplicationStorage"
}

### web.cache.web_cache.ApplicationStorage.stopped

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.cache.web_cache.ApplicationStorage"
}

### web.cache.web_cache.BaseExternalCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_CONFIGS_DIR_NAME", 
    "_EXTERNAL_CONFIG_URL", 
    "_cancelSync", 
    "_createManifest", 
    "_onConfigLoaded", 
    "_onConfigSaved", 
    "_onManifestDownloadFailed", 
    "_onManifestParsingFailed", 
    "_onResourceLoaded", 
    "_onResourceStored", 
    "_onTimeout", 
    "_prefetchEnd", 
    "_prepareToUpdate", 
    "_startSync", 
    "close", 
    "decodeConfig", 
    "getLoaded", 
    "prefetchEnd", 
    "prefetchStart", 
    "synced", 
    "syncing"
  ], 
  "bases": [
    "web.cache.web_cache.WebExternalCache"
  ]
}

### web.cache.web_cache.BaseExternalCache._cancelSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCache"
}

**Additional Topics:** Client-Server Communication

### web.cache.web_cache.BaseExternalCache._createManifest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCache"
}

### web.cache.web_cache.BaseExternalCache._onConfigLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, rawConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCache"
}

**Additional Topics:** Resources and Configuration

### web.cache.web_cache.BaseExternalCache._onConfigSaved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, key, config, filename, stored)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCache"
}

**Additional Topics:** Resources and Configuration

### web.cache.web_cache.BaseExternalCache._onManifestDownloadFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCache"
}

### web.cache.web_cache.BaseExternalCache._onManifestParsingFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCache"
}

### web.cache.web_cache.BaseExternalCache._onResourceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appName, url, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCache"
}

**Additional Topics:** Resources and Configuration

### web.cache.web_cache.BaseExternalCache._onResourceStored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, key, filename, stored)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCache"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### web.cache.web_cache.BaseExternalCache._onTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCache"
}

**Additional Topics:** Timers and Scheduling

### web.cache.web_cache.BaseExternalCache._prefetchEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCache"
}

### web.cache.web_cache.BaseExternalCache._prepareToUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCache"
}

### web.cache.web_cache.BaseExternalCache._startSync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCache"
}

**Additional Topics:** Client-Server Communication

### web.cache.web_cache.BaseExternalCache.close

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCache"
}

### web.cache.web_cache.BaseExternalCache.decodeConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, rawConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCache"
}

**Additional Topics:** Resources and Configuration

### web.cache.web_cache.BaseExternalCache.getLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCache"
}

### web.cache.web_cache.BaseExternalCache.prefetchEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCache"
}

### web.cache.web_cache.BaseExternalCache.prefetchStart

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCache"
}

### web.cache.web_cache.BaseExternalCache.synced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.cache.web_cache.BaseExternalCache"
}

**Additional Topics:** Client-Server Communication

### web.cache.web_cache.BaseExternalCache.syncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.cache.web_cache.BaseExternalCache"
}

**Additional Topics:** Client-Server Communication

### web.cache.web_cache.BaseExternalCacheManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_DEFAULT_SYNC_TIMEOUT", 
    "_REQUEST_TIMEOUT", 
    "_createCache", 
    "_createCacheInstance", 
    "_destroyCache", 
    "_load", 
    "_onResponse", 
    "_onTimeout", 
    "_registerCaller", 
    "_sendResult", 
    "_sendResultToCallers", 
    "_sync", 
    "destroy", 
    "get", 
    "isSynced", 
    "isSyncing", 
    "load", 
    "restart", 
    "sync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.cache.web_cache.BaseExternalCacheManager._createCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager"
}

### web.cache.web_cache.BaseExternalCacheManager._createCacheInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager"
}

### web.cache.web_cache.BaseExternalCacheManager._destroyCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager"
}

**Additional Topics:** Damage and Destruction

### web.cache.web_cache.BaseExternalCacheManager._load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager"
}

### web.cache.web_cache.BaseExternalCacheManager._onResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication

### web.cache.web_cache.BaseExternalCacheManager._onTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager"
}

**Additional Topics:** Timers and Scheduling

### web.cache.web_cache.BaseExternalCacheManager._registerCaller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, caller, timeout)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication

### web.cache.web_cache.BaseExternalCacheManager._sendResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callerID, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager"
}

### web.cache.web_cache.BaseExternalCacheManager._sendResultToCallers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication

### web.cache.web_cache.BaseExternalCacheManager._sync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication

### web.cache.web_cache.BaseExternalCacheManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager"
}

**Additional Topics:** Damage and Destruction

### web.cache.web_cache.BaseExternalCacheManager.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager"
}

### web.cache.web_cache.BaseExternalCacheManager.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication

### web.cache.web_cache.BaseExternalCacheManager.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication

### web.cache.web_cache.BaseExternalCacheManager.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager"
}

### web.cache.web_cache.BaseExternalCacheManager.restart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager"
}

### web.cache.web_cache.BaseExternalCacheManager.sync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication

### web.cache.web_cache.CachePrefetchResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "BUSY", 
    "CACHE_SYNC_TIMEOUT", 
    "CLOSED", 
    "FAIL", 
    "MGR_SYNC_TIMEOUT", 
    "RESTART", 
    "SUCCESS", 
    "WRONG_CONFIG"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.cache.web_cache.CacheStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "INITIALIZED", 
    "SYNCED", 
    "SYNCING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.cache.web_cache.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Events and Handlers

### web.cache.web_cache.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.Event"
}

**Additional Topics:** Events and Handlers

### web.cache.web_cache.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### web.cache.web_cache.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.EventManager"
}

**Additional Topics:** Events and Handlers

### web.cache.web_cache.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.cache.web_cache.EventManager"
}

**Additional Topics:** Events and Handlers

### web.cache.web_cache.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.EventManager"
}

**Additional Topics:** Events and Handlers

### web.cache.web_cache.IWebExternalCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "IStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.cache.web_cache.IWebExternalCache.IStorage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.IWebExternalCache"
}

### web.cache.web_cache.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### web.cache.web_cache.WebDownloader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_WebDownloader__onDownload", 
    "close", 
    "download", 
    "downloadLowPriority", 
    "setPause", 
    "stopped"
  ], 
  "bases": [
    "helpers.web.downloader.IDownloader"
  ]
}

**Additional Topics:** Crew and Skills

### web.cache.web_cache.WebDownloader._WebDownloader__onDownload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, callback, data, lastModified, expires)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.WebDownloader"
}

**Additional Topics:** Crew and Skills

### web.cache.web_cache.WebDownloader.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.WebDownloader"
}

**Additional Topics:** Crew and Skills

### web.cache.web_cache.WebDownloader.download

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.WebDownloader"
}

**Additional Topics:** Crew and Skills

### web.cache.web_cache.WebDownloader.downloadLowPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.WebDownloader"
}

**Additional Topics:** Crew and Skills

### web.cache.web_cache.WebDownloader.setPause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.WebDownloader"
}

**Additional Topics:** Crew and Skills

### web.cache.web_cache.WebDownloader.stopped

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.cache.web_cache.WebDownloader"
}

**Additional Topics:** Crew and Skills

### web.cache.web_cache.WebExternalCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_WebExternalCache__checkPrefetchEnd", 
    "_WebExternalCache__closeDownloader", 
    "_WebExternalCache__onManifestLoaded", 
    "_onResourceLoaded", 
    "_onResourceStored", 
    "close", 
    "get", 
    "getRelativeFromAbsolute", 
    "getRelativePath", 
    "load", 
    "loadCustomUrls", 
    "prefetchEnd", 
    "prefetchStart", 
    "rootDirPath", 
    "setPause", 
    "stopWorkers", 
    "update"
  ], 
  "bases": [
    "web.web_external_cache.IWebExternalCache"
  ]
}

### web.cache.web_cache.WebExternalCache._WebExternalCache__checkPrefetchEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.WebExternalCache"
}

### web.cache.web_cache.WebExternalCache._WebExternalCache__closeDownloader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.WebExternalCache"
}

**Additional Topics:** Crew and Skills

### web.cache.web_cache.WebExternalCache._WebExternalCache__onManifestLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.WebExternalCache"
}

### web.cache.web_cache.WebExternalCache._onResourceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appName, url, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.WebExternalCache"
}

**Additional Topics:** Resources and Configuration

### web.cache.web_cache.WebExternalCache._onResourceStored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, key, filename, stored)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.WebExternalCache"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### web.cache.web_cache.WebExternalCache.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.WebExternalCache"
}

### web.cache.web_cache.WebExternalCache.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.WebExternalCache"
}

### web.cache.web_cache.WebExternalCache.getRelativeFromAbsolute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, absolute)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.WebExternalCache"
}

### web.cache.web_cache.WebExternalCache.getRelativePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.WebExternalCache"
}

**Additional Topics:** File System and Packages

### web.cache.web_cache.WebExternalCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.WebExternalCache"
}

### web.cache.web_cache.WebExternalCache.loadCustomUrls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, urls, appName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.WebExternalCache"
}

### web.cache.web_cache.WebExternalCache.prefetchEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.WebExternalCache"
}

### web.cache.web_cache.WebExternalCache.prefetchStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.WebExternalCache"
}

### web.cache.web_cache.WebExternalCache.rootDirPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.cache.web_cache.WebExternalCache"
}

**Additional Topics:** File System and Packages

### web.cache.web_cache.WebExternalCache.setPause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.WebExternalCache"
}

### web.cache.web_cache.WebExternalCache.stopWorkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.WebExternalCache"
}

### web.cache.web_cache.WebExternalCache.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, manifest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.cache.web_cache.WebExternalCache"
}

### web.cache.web_cache._WORKERS_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### web.cache.web_cache._logger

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

### web.cache.web_cache.createManifestRecord

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### web.cache.web_cache.generateKey

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### web.cache.web_cache.partial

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

### web.cache.web_cache.safeCancelCallback

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callbackID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### web.cache.web_cache.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- web.cache.web_cache.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.cache.web_cache.BaseExternalCacheManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.cache.web_cache.BaseExternalCacheManager - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCacheManager.load (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCacheManager._sync (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCacheManager._onResponse (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCacheManager.get (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCacheManager._createCache (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCacheManager.sync (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager - **DECLARES_PROPERTY** -> web.cache.web_cache.BaseExternalCacheManager.isSyncing (Runtime property descriptor)
- web.cache.web_cache.BaseExternalCacheManager - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCacheManager._destroyCache (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCacheManager._load (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCacheManager._sendResult (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCacheManager._onTimeout (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCacheManager._registerCaller (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager - **DECLARES_PROPERTY** -> web.cache.web_cache.BaseExternalCacheManager.isSynced (Runtime property descriptor)
- web.cache.web_cache.BaseExternalCacheManager - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCacheManager._createCacheInstance (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCacheManager.restart (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCacheManager._sendResultToCallers (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCacheManager - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCacheManager.destroy (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache - **INHERITS** -> web.cache.web_cache.WebExternalCache (Runtime class __bases__)
- web.cache.web_cache.BaseExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCache._createManifest (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCache.prefetchEnd (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache - **DECLARES_PROPERTY** -> web.cache.web_cache.BaseExternalCache.syncing (Runtime property descriptor)
- web.cache.web_cache.BaseExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCache._onConfigSaved (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCache.prefetchStart (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCache.close (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache - **DECLARES_PROPERTY** -> web.cache.web_cache.BaseExternalCache.synced (Runtime property descriptor)
- web.cache.web_cache.BaseExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCache._prefetchEnd (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCache.getLoaded (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCache._onTimeout (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCache._onResourceStored (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCache._onResourceLoaded (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCache._cancelSync (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCache._onManifestParsingFailed (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCache.decodeConfig (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCache._onConfigLoaded (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCache._prepareToUpdate (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCache._onManifestDownloadFailed (Runtime class dictionary)
- web.cache.web_cache.BaseExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.BaseExternalCache._startSync (Runtime class dictionary)
- web.cache.web_cache.CacheStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.cache.web_cache.IWebExternalCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.cache.web_cache.IWebExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.IWebExternalCache.IStorage (Runtime class dictionary)
- web.cache.web_cache - **IMPORTS** -> future.moves.urllib.parse (Runtime module namespace reference)
- web.cache.web_cache - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- web.cache.web_cache.ApplicationStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.cache.web_cache.ApplicationStorage - **DECLARES_METHOD** -> web.cache.web_cache.ApplicationStorage.load (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage - **DECLARES_METHOD** -> web.cache.web_cache.ApplicationStorage.getAppFiles (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage - **DECLARES_METHOD** -> web.cache.web_cache.ApplicationStorage.addAppFile (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage - **DECLARES_METHOD** -> web.cache.web_cache.ApplicationStorage.isAppFileExist (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage - **DECLARES_PROPERTY** -> web.cache.web_cache.ApplicationStorage.rootDirPath (Runtime property descriptor)
- web.cache.web_cache.ApplicationStorage - **DECLARES_METHOD** -> web.cache.web_cache.ApplicationStorage.close (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage - **DECLARES_METHOD** -> web.cache.web_cache.ApplicationStorage.isFileExist (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage - **DECLARES_METHOD** -> web.cache.web_cache.ApplicationStorage.addApp (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage - **DECLARES_METHOD** -> web.cache.web_cache.ApplicationStorage.removeApp (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage - **DECLARES_METHOD** -> web.cache.web_cache.ApplicationStorage.getApps (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage - **DECLARES_METHOD** -> web.cache.web_cache.ApplicationStorage.removeAppFile (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage - **DECLARES_METHOD** -> web.cache.web_cache.ApplicationStorage.getApp (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage - **DECLARES_PROPERTY** -> web.cache.web_cache.ApplicationStorage.stopped (Runtime property descriptor)
- web.cache.web_cache.ApplicationStorage - **DECLARES_METHOD** -> web.cache.web_cache.ApplicationStorage.restartWorker (Runtime class dictionary)
- web.cache.web_cache.ApplicationStorage - **DECLARES_METHOD** -> web.cache.web_cache.ApplicationStorage.stopWorker (Runtime class dictionary)
- web.cache.web_cache.WebDownloader - **INHERITS** -> helpers.web.downloader.IDownloader (Runtime class __bases__)
- web.cache.web_cache.WebDownloader - **DECLARES_METHOD** -> web.cache.web_cache.WebDownloader.downloadLowPriority (Runtime class dictionary)
- web.cache.web_cache.WebDownloader - **DECLARES_METHOD** -> web.cache.web_cache.WebDownloader.setPause (Runtime class dictionary)
- web.cache.web_cache.WebDownloader - **DECLARES_PROPERTY** -> web.cache.web_cache.WebDownloader.stopped (Runtime property descriptor)
- web.cache.web_cache.WebDownloader - **DECLARES_METHOD** -> web.cache.web_cache.WebDownloader.close (Runtime class dictionary)
- web.cache.web_cache.WebDownloader - **DECLARES_METHOD** -> web.cache.web_cache.WebDownloader.download (Runtime class dictionary)
- web.cache.web_cache.WebDownloader - **DECLARES_METHOD** -> web.cache.web_cache.WebDownloader._WebDownloader__onDownload (Runtime class dictionary)
- web.cache.web_cache - **IMPORTS** -> hashlib (Runtime module namespace reference)
- web.cache.web_cache - **IMPORTS** -> logging (Runtime module namespace reference)
- web.cache.web_cache.CachePrefetchResult - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.cache.web_cache - **IMPORTS** -> itertools (Runtime module namespace reference)
- web.cache.web_cache.WebExternalCache - **INHERITS** -> web.web_external_cache.IWebExternalCache (Runtime class __bases__)
- web.cache.web_cache.WebExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.WebExternalCache.load (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.WebExternalCache._WebExternalCache__closeDownloader (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.WebExternalCache.get (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.WebExternalCache.update (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.WebExternalCache.setPause (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache - **DECLARES_PROPERTY** -> web.cache.web_cache.WebExternalCache.rootDirPath (Runtime property descriptor)
- web.cache.web_cache.WebExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.WebExternalCache._WebExternalCache__checkPrefetchEnd (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.WebExternalCache.close (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.WebExternalCache.getRelativeFromAbsolute (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.WebExternalCache.prefetchStart (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.WebExternalCache._onResourceStored (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.WebExternalCache._onResourceLoaded (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.WebExternalCache.prefetchEnd (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.WebExternalCache.stopWorkers (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.WebExternalCache.getRelativePath (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.WebExternalCache.loadCustomUrls (Runtime class dictionary)
- web.cache.web_cache.WebExternalCache - **DECLARES_METHOD** -> web.cache.web_cache.WebExternalCache._WebExternalCache__onManifestLoaded (Runtime class dictionary)
- web.cache.web_cache.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.cache.web_cache.EventManager - **DECLARES_PROPERTY** -> web.cache.web_cache.EventManager.hasAnyListener (Runtime property descriptor)
- web.cache.web_cache.EventManager - **DECLARES_METHOD** -> web.cache.web_cache.EventManager.clear (Runtime class dictionary)
- web.cache.web_cache.EventManager - **DECLARES_METHOD** -> web.cache.web_cache.EventManager.register (Runtime class dictionary)
- web.cache.web_cache - **IMPORTS** -> json (Runtime module namespace reference)
- web.cache.web_cache - **IMPORTS** -> typing (Runtime module namespace reference)
- web.cache.web_cache - **IMPORTS** -> os (Runtime module namespace reference)
- web.cache.web_cache - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- web.cache.web_cache.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- web.cache.web_cache.Event - **DECLARES_METHOD** -> web.cache.web_cache.Event.clear (Runtime class dictionary)