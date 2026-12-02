# gui.game_loading.resources.cdn.cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Resources and Configuration
- **Identifier:** REPL://module/gui.game_loading.resources.cdn.cache
- **Objects:** 126
- **Updated:** 2026-12-02 11:05:41

## Objects

### gui.game_loading.resources.cdn.cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/resources/cdn/cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BaseExternalCache", 
    "BaseExternalCacheManager", 
    "CDN_CACHE_SYNC_TIMEOUT", 
    "CachePrefetchResult", 
    "CdnCacheParamsModel", 
    "DOWNLOAD_SLIDES_MULTIPLAYER", 
    "GameLoadingCdnCache", 
    "GameLoadingCdnCacheMgr", 
    "IItemsCache", 
    "ILobbyContext", 
    "LocalSlideModel", 
    "NEWBIES_BATTLES_LIMIT", 
    "SequenceCohorts", 
    "SequenceOrders", 
    "_logger", 
    "createConfigModel", 
    "createManifestRecord", 
    "dependency", 
    "history", 
    "isPlayerAccount", 
    "itertools", 
    "loggers", 
    "os", 
    "playerEvents", 
    "random", 
    "typing", 
    "urlparse"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCache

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

### gui.game_loading.resources.cdn.cache.BaseExternalCache._cancelSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCache._createManifest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCache._onConfigLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, rawConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache"
}

### gui.game_loading.resources.cdn.cache.BaseExternalCache._onConfigSaved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, key, config, filename, stored)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache"
}

### gui.game_loading.resources.cdn.cache.BaseExternalCache._onManifestDownloadFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCache._onManifestParsingFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCache._onResourceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appName, url, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCache._onResourceStored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, key, filename, stored)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.game_loading.resources.cdn.cache.BaseExternalCache._onTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.game_loading.resources.cdn.cache.BaseExternalCache._prefetchEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCache._prepareToUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCache._startSync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCache.close

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCache.decodeConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, rawConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache"
}

### gui.game_loading.resources.cdn.cache.BaseExternalCache.getLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCache.prefetchEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCache.prefetchStart

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCache.synced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCache.syncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager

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

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._createCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._createCacheInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._destroyCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._onResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._onTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._registerCaller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, caller, timeout)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._sendResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callerID, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._sendResultToCallers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._sync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.restart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.sync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.CDN_CACHE_SYNC_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

300.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.game_loading.resources.cdn.cache.CachePrefetchResult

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

### gui.game_loading.resources.cdn.cache.CdnCacheParamsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "cohort", 
    "configUrl", 
    "isItemsCacheParamsReady", 
    "isReady", 
    "isServerSettingsParamsReady", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.CdnCacheParamsModel.isItemsCacheParamsReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.CdnCacheParamsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.CdnCacheParamsModel.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.CdnCacheParamsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.CdnCacheParamsModel.isServerSettingsParamsReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.CdnCacheParamsModel"
}

### gui.game_loading.resources.cdn.cache.CdnCacheParamsModel.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.CdnCacheParamsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.DOWNLOAD_SLIDES_MULTIPLAYER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_CACHE_DIR_NAME", 
    "_CONFIGS_DIR_NAME", 
    "_RESOURCES_SUB_DIR_NAME", 
    "_WORKERS_LIMIT", 
    "_createManifest", 
    "_history", 
    "_safeSelectSlideFromSequence", 
    "_selectSlideFromDefaultSequence", 
    "_selectSlideFromSequence", 
    "getLoaded", 
    "load", 
    "nextSlide"
  ], 
  "bases": [
    "web.cache.web_cache.BaseExternalCache"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCache._createManifest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCache._history

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCache._safeSelectSlideFromSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCache._selectSlideFromDefaultSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCache._selectSlideFromSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCache.getLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCache.nextSlide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_DEFAULT_SYNC_TIMEOUT", 
    "_REQUEST_TIMEOUT", 
    "_createCache", 
    "_getCohort", 
    "_getExternalConfigUrl", 
    "_onItemsCacheUpdated", 
    "_onServerSettingsChanged", 
    "_onServerSettingsUpdated", 
    "_onSynced", 
    "_tryToDownload", 
    "destroy", 
    "nextSlide", 
    "onConnected", 
    "onDisconnected", 
    "stopSync"
  ], 
  "bases": [
    "web.cache.web_cache.BaseExternalCacheManager"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._createCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._getCohort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._getExternalConfigUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr"
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._onItemsCacheUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr"
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._onServerSettingsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr"
}

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._onSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._tryToDownload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr.nextSlide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr.stopSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_loading.resources.cdn.cache.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.ILobbyContext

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

### gui.game_loading.resources.cdn.cache.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

### gui.game_loading.resources.cdn.cache.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

### gui.game_loading.resources.cdn.cache.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.cdn.cache.LocalSlideModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_historyKey", 
    "historyKey", 
    "isDownloaded"
  ], 
  "bases": [
    "gui.game_loading.resources.models.LocalImageModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.LocalSlideModel.historyKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.cache.LocalSlideModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.LocalSlideModel.isDownloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.LocalSlideModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.NEWBIES_BATTLES_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.SequenceCohorts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DEFAULT", 
    "NEWBIES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getDefaults"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.SequenceCohorts._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.SequenceCohorts"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.SequenceCohorts.getDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.SequenceCohorts"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.SequenceOrders

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "RANDOM", 
    "SUBSEQUENTLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.SequenceOrders._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.cache.SequenceOrders"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache._logger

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

### gui.game_loading.resources.cdn.cache.createConfigModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rawData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.game_loading.resources.cdn.cache.createManifestRecord

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.isPlayerAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.cache.playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.game_loading.resources.cdn.cache - **IMPORTS** -> gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.resources.cdn.cache.SequenceOrders - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.SequenceOrders - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.SequenceOrders - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.SequenceOrders._member_type_ (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.CdnCacheParamsModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.CdnCacheParamsModel - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.CdnCacheParamsModel.reset (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.CdnCacheParamsModel - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.cache.CdnCacheParamsModel.isReady (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.CdnCacheParamsModel - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.cache.CdnCacheParamsModel.isItemsCacheParamsReady (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.CdnCacheParamsModel - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.cache.CdnCacheParamsModel.isServerSettingsParamsReady (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr - **INHERITS** -> web.cache.web_cache.BaseExternalCacheManager (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._createCache (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._getCohort (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._onServerSettingsUpdated (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._getExternalConfigUrl (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr.onDisconnected (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr.onConnected (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr.stopSync (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._tryToDownload (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr.nextSlide (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._onServerSettingsChanged (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr.destroy (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._onSynced (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.GameLoadingCdnCacheMgr._onItemsCacheUpdated (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache - **INHERITS** -> web.cache.web_cache.WebExternalCache (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCache._createManifest (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCache.prefetchEnd (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.cache.BaseExternalCache.syncing (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCache._onConfigSaved (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCache.prefetchStart (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCache.close (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.cache.BaseExternalCache.synced (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCache._prefetchEnd (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCache.getLoaded (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCache._onTimeout (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCache._onResourceStored (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCache._onResourceLoaded (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCache._cancelSync (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCache._onManifestParsingFailed (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCache.decodeConfig (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCache._onConfigLoaded (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCache._prepareToUpdate (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCache._onManifestDownloadFailed (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCache._startSync (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache - **IMPORTS** -> random (Runtime module namespace reference)
- gui.game_loading.resources.cdn.cache.LocalSlideModel - **INHERITS** -> gui.game_loading.resources.models.LocalImageModel (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.LocalSlideModel - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.cache.LocalSlideModel.historyKey (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.LocalSlideModel - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.LocalSlideModel.isDownloaded (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.cache.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.update (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.clear (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.cache.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.ILobbyContext - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.load (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._sync (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._onResponse (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.get (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._createCache (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.sync (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.isSyncing (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._destroyCache (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._load (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._sendResult (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._onTimeout (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._registerCaller (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.isSynced (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._createCacheInstance (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.restart (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCacheManager._sendResultToCallers (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.BaseExternalCacheManager.destroy (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_loading.resources.cdn.cache.CachePrefetchResult - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache - **IMPORTS** -> os (Runtime module namespace reference)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCache - **INHERITS** -> web.cache.web_cache.BaseExternalCache (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.GameLoadingCdnCache.load (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.GameLoadingCdnCache._createManifest (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCache - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.cache.GameLoadingCdnCache._history (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.GameLoadingCdnCache._safeSelectSlideFromSequence (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.GameLoadingCdnCache.getLoaded (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.GameLoadingCdnCache._selectSlideFromDefaultSequence (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.GameLoadingCdnCache._selectSlideFromSequence (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.GameLoadingCdnCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.GameLoadingCdnCache.nextSlide (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache - **IMPORTS** -> urlparse (Runtime module namespace reference)
- gui.game_loading.resources.cdn.cache - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_loading.resources.cdn.cache - **IMPORTS** -> itertools (Runtime module namespace reference)
- gui.game_loading.resources.cdn.cache - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_loading.resources.cdn.cache.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.IItemsCache - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.cache.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.IItemsCache - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.cache.IItemsCache.items (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.IItemsCache - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.cache.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_loading.resources.cdn.cache.IItemsCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.IItemsCache.update (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.IItemsCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.IItemsCache.fini (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.IItemsCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.IItemsCache.init (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.IItemsCache - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.SequenceCohorts - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.SequenceCohorts - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_loading.resources.cdn.cache.SequenceCohorts - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.SequenceCohorts._member_type_ (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache.SequenceCohorts - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.cache.SequenceCohorts.getDefaults (Runtime class dictionary)
- gui.game_loading.resources.cdn.cache - **IMPORTS** -> gui.game_loading.resources.cdn.history (Runtime module namespace reference)