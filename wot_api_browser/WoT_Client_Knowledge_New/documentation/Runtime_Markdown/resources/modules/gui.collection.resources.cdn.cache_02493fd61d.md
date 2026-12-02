# gui.collection.resources.cdn.cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Resources and Configuration
- **Identifier:** REPL://module/gui.collection.resources.cdn.cache
- **Objects:** 123
- **Updated:** 2026-12-02 11:04:53

## Objects

### gui.collection.resources.cdn.cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/collection/resources/cdn/cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BaseExternalCache", 
    "BaseExternalCacheManager", 
    "BigWorld", 
    "CachePrefetchResult", 
    "CacheStates", 
    "CdnCacheParamsModel", 
    "CollectionsCdnCache", 
    "CollectionsCdnCacheMgr", 
    "ICollectionsSystemController", 
    "ILobbyContext", 
    "ImageModel", 
    "_g_config", 
    "_getConfig", 
    "_logger", 
    "_updateConfig", 
    "createConfigModel", 
    "createManifestRecord", 
    "dependency", 
    "first", 
    "loggers", 
    "typing", 
    "urlparse"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCache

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCache._cancelSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCache._createManifest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCache._onConfigLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, rawConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache"
}

### gui.collection.resources.cdn.cache.BaseExternalCache._onConfigSaved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, key, config, filename, stored)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache"
}

### gui.collection.resources.cdn.cache.BaseExternalCache._onManifestDownloadFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCache._onManifestParsingFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCache._onResourceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appName, url, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCache._onResourceStored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, key, filename, stored)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.collection.resources.cdn.cache.BaseExternalCache._onTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.collection.resources.cdn.cache.BaseExternalCache._prefetchEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCache._prepareToUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCache._startSync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCache.close

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCache.decodeConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, rawConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache"
}

### gui.collection.resources.cdn.cache.BaseExternalCache.getLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCache.prefetchEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCache.prefetchStart

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCache.synced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCache.syncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCacheManager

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCacheManager._createCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCacheManager._createCacheInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCacheManager._destroyCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCacheManager._load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCacheManager._onResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCacheManager._onTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.collection.resources.cdn.cache.BaseExternalCacheManager._registerCaller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, caller, timeout)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCacheManager._sendResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callerID, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCacheManager._sendResultToCallers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCacheManager._sync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCacheManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCacheManager.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCacheManager.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCacheManager.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCacheManager.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCacheManager.restart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.BaseExternalCacheManager.sync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.CachePrefetchResult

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.CacheStates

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.CdnCacheParamsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "configUrl", 
    "isReady", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.CdnCacheParamsModel.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.cache.CdnCacheParamsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.CdnCacheParamsModel.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.CdnCacheParamsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.CollectionsCdnCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_CollectionsCdnCache__CDN_CACHE_DIR", 
    "_CollectionsCdnCache__CDN_WORKERS", 
    "_CollectionsCdnCache__collectionsSystem", 
    "_createManifest", 
    "_prepareToUpdate", 
    "_startSync", 
    "getImages"
  ], 
  "bases": [
    "web.cache.web_cache.BaseExternalCache"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.CollectionsCdnCache._createManifest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.CollectionsCdnCache._prepareToUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.CollectionsCdnCache._startSync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.CollectionsCdnCache.getImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, imagesIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_CollectionsCdnCacheMgr__getExternalConfigUrl", 
    "_CollectionsCdnCacheMgr__lobbyCtx", 
    "_CollectionsCdnCacheMgr__onServerSettingsChanged", 
    "_CollectionsCdnCacheMgr__onSynced", 
    "_CollectionsCdnCacheMgr__packImages", 
    "_CollectionsCdnCacheMgr__tryToDownload", 
    "_CollectionsCdnCacheMgr__update", 
    "_DEFAULT_SYNC_TIMEOUT", 
    "_REQUEST_TIMEOUT", 
    "_createCache", 
    "getImagesPaths", 
    "startSync", 
    "stopSync"
  ], 
  "bases": [
    "web.cache.web_cache.BaseExternalCacheManager"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__getExternalConfigUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr"
}

### gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr"
}

### gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__onSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__packImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, images)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__tryToDownload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._createCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr.getImagesPaths

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr.startSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr.stopSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.ICollectionsSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "cache", 
    "getCollection", 
    "getCollectionByName", 
    "getCollectionIDs", 
    "getCollectionItem", 
    "getCollections", 
    "getLinkedCollections", 
    "getMaxItemCount", 
    "getMaxProgressItemCount", 
    "getNewCollectionItemCount", 
    "getNewLinkedCollectionsItemCount", 
    "getReceivedItemCount", 
    "getReceivedProgressItemCount", 
    "isCollectionCompleted", 
    "isEnabled", 
    "isItemReceived", 
    "isRelatedEventActive", 
    "isRewardReceived", 
    "onAvailabilityChanged", 
    "onBalanceUpdated", 
    "onServerSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.collection.resources.cdn.cache.ICollectionsSystemController.cache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getCollectionByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getCollectionIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getCollections

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getLinkedCollections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getMaxItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getMaxProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getNewCollectionItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getReceivedItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.collection.resources.cdn.cache.ICollectionsSystemController.getReceivedProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.collection.resources.cdn.cache.ICollectionsSystemController.isCollectionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.collection.resources.cdn.cache.ICollectionsSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.collection.resources.cdn.cache.ICollectionsSystemController.isItemReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.collection.resources.cdn.cache.ICollectionsSystemController.isRelatedEventActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.collection.resources.cdn.cache.ICollectionsSystemController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, requiredCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.collection.resources.cdn.cache.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

### gui.collection.resources.cdn.cache.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

### gui.collection.resources.cdn.cache.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.cdn.cache.ImageModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ImageModel__id", 
    "_ImageModel__imageCacheKey", 
    "getGFPath", 
    "group", 
    "id", 
    "isDownloaded", 
    "name", 
    "sub", 
    "url"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.ImageModel.getGFPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fileCache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ImageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, User Interface

### gui.collection.resources.cdn.cache.ImageModel.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.cdn.cache.ImageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.ImageModel.isDownloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fileCache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.cdn.cache.ImageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache._getConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.collection.resources.cdn.cache._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.collection.resources.cdn.cache._updateConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.collection.resources.cdn.cache.createConfigModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rawData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.collection.resources.cdn.cache.createManifestRecord

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.cdn.cache.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.collection.resources.cdn.cache - **IMPORTS** -> gui.collection.loggers (Runtime module namespace reference)
- gui.collection.resources.cdn.cache.CdnCacheParamsModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.collection.resources.cdn.cache.CdnCacheParamsModel - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.CdnCacheParamsModel.reset (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CdnCacheParamsModel - **DECLARES_PROPERTY** -> gui.collection.resources.cdn.cache.CdnCacheParamsModel.isReady (Runtime property descriptor)
- gui.collection.resources.cdn.cache.BaseExternalCache - **INHERITS** -> web.cache.web_cache.WebExternalCache (Runtime class __bases__)
- gui.collection.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCache._createManifest (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCache.prefetchEnd (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache - **DECLARES_PROPERTY** -> gui.collection.resources.cdn.cache.BaseExternalCache.syncing (Runtime property descriptor)
- gui.collection.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCache._onConfigSaved (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCache.prefetchStart (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCache.close (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache - **DECLARES_PROPERTY** -> gui.collection.resources.cdn.cache.BaseExternalCache.synced (Runtime property descriptor)
- gui.collection.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCache._prefetchEnd (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCache.getLoaded (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCache._onTimeout (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCache._onResourceStored (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCache._onResourceLoaded (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCache._cancelSync (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCache._onManifestParsingFailed (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCache.decodeConfig (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCache._onConfigLoaded (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCache._prepareToUpdate (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCache._onManifestDownloadFailed (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCache._startSync (Runtime class dictionary)
- gui.collection.resources.cdn.cache - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.collection.resources.cdn.cache.CollectionsCdnCache - **INHERITS** -> web.cache.web_cache.BaseExternalCache (Runtime class __bases__)
- gui.collection.resources.cdn.cache.CollectionsCdnCache - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.CollectionsCdnCache._createManifest (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCache - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.CollectionsCdnCache._prepareToUpdate (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCache - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.CollectionsCdnCache._startSync (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCache - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.CollectionsCdnCache.getImages (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_PROPERTY** -> gui.collection.resources.cdn.cache.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.update (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.clear (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_PROPERTY** -> gui.collection.resources.cdn.cache.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.collection.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CacheStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCacheManager.load (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCacheManager._sync (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCacheManager._onResponse (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCacheManager.get (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCacheManager._createCache (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCacheManager.sync (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_PROPERTY** -> gui.collection.resources.cdn.cache.BaseExternalCacheManager.isSyncing (Runtime property descriptor)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCacheManager._destroyCache (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCacheManager._load (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCacheManager._sendResult (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCacheManager._onTimeout (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCacheManager._registerCaller (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_PROPERTY** -> gui.collection.resources.cdn.cache.BaseExternalCacheManager.isSynced (Runtime property descriptor)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCacheManager._createCacheInstance (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCacheManager.restart (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCacheManager._sendResultToCallers (Runtime class dictionary)
- gui.collection.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.BaseExternalCacheManager.destroy (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.collection.resources.cdn.cache.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ICollectionsSystemController.getCollection (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController - **DECLARES_PROPERTY** -> gui.collection.resources.cdn.cache.ICollectionsSystemController.cache (Runtime property descriptor)
- gui.collection.resources.cdn.cache.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ICollectionsSystemController.getCollections (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ICollectionsSystemController - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CachePrefetchResult - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.collection.resources.cdn.cache - **IMPORTS** -> urlparse (Runtime module namespace reference)
- gui.collection.resources.cdn.cache - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr - **INHERITS** -> web.cache.web_cache.BaseExternalCacheManager (Runtime class __bases__)
- gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__update (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__packImages (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__tryToDownload (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._createCache (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__getExternalConfigUrl (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__onServerSettingsChanged (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__onSynced (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr.getImagesPaths (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr.stopSync (Runtime class dictionary)
- gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.CollectionsCdnCacheMgr.startSync (Runtime class dictionary)
- gui.collection.resources.cdn.cache - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.collection.resources.cdn.cache.ImageModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.collection.resources.cdn.cache.ImageModel - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ImageModel.isDownloaded (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ImageModel - **DECLARES_METHOD** -> gui.collection.resources.cdn.cache.ImageModel.getGFPath (Runtime class dictionary)
- gui.collection.resources.cdn.cache.ImageModel - **DECLARES_PROPERTY** -> gui.collection.resources.cdn.cache.ImageModel.id (Runtime property descriptor)
- gui.collection.resources.cdn.cache - **IMPORTS** -> BigWorld (Runtime module namespace reference)