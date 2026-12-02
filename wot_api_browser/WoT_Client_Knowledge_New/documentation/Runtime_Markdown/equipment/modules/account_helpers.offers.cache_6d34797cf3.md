# account_helpers.offers.cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.offers.cache
- **Objects:** 104
- **Updated:** 2026-12-02 10:57:15

## Objects

### account_helpers.offers.cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/offers/cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BaseExternalCache", 
    "BaseExternalCacheManager", 
    "CdnResourcesCache", 
    "ExternalCache", 
    "ILobbyContext", 
    "IOffersDataProvider", 
    "_CDN_CACHE_DIR", 
    "_CDN_WORKERS", 
    "_logger", 
    "absolute_import", 
    "createManifestRecord", 
    "dependency", 
    "logging", 
    "parse", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.BaseExternalCache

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

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.BaseExternalCache._cancelSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.offers.cache.BaseExternalCache._createManifest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.BaseExternalCache._onConfigLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, rawConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### account_helpers.offers.cache.BaseExternalCache._onConfigSaved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, key, config, filename, stored)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### account_helpers.offers.cache.BaseExternalCache._onManifestDownloadFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.BaseExternalCache._onManifestParsingFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.BaseExternalCache._onResourceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appName, url, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### account_helpers.offers.cache.BaseExternalCache._onResourceStored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, key, filename, stored)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### account_helpers.offers.cache.BaseExternalCache._onTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache"
}

**Additional Topics:** Store and Purchases, Timers and Scheduling

### account_helpers.offers.cache.BaseExternalCache._prefetchEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.BaseExternalCache._prepareToUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.BaseExternalCache._startSync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.offers.cache.BaseExternalCache.close

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.BaseExternalCache.decodeConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, rawConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### account_helpers.offers.cache.BaseExternalCache.getLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.BaseExternalCache.prefetchEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.BaseExternalCache.prefetchStart

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCache"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.BaseExternalCache.synced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.cache.BaseExternalCache"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.offers.cache.BaseExternalCache.syncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.cache.BaseExternalCache"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.offers.cache.BaseExternalCacheManager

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

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.BaseExternalCacheManager._createCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.BaseExternalCacheManager._createCacheInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.BaseExternalCacheManager._destroyCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager"
}

**Additional Topics:** Damage and Destruction, Store and Purchases

### account_helpers.offers.cache.BaseExternalCacheManager._load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.BaseExternalCacheManager._onResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.offers.cache.BaseExternalCacheManager._onTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager"
}

**Additional Topics:** Store and Purchases, Timers and Scheduling

### account_helpers.offers.cache.BaseExternalCacheManager._registerCaller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, caller, timeout)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.offers.cache.BaseExternalCacheManager._sendResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callerID, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.BaseExternalCacheManager._sendResultToCallers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.offers.cache.BaseExternalCacheManager._sync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.offers.cache.BaseExternalCacheManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager"
}

**Additional Topics:** Damage and Destruction, Store and Purchases

### account_helpers.offers.cache.BaseExternalCacheManager.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.BaseExternalCacheManager.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.offers.cache.BaseExternalCacheManager.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.offers.cache.BaseExternalCacheManager.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.BaseExternalCacheManager.restart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.BaseExternalCacheManager.sync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.BaseExternalCacheManager"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.offers.cache.CdnResourcesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_DEFAULT_SYNC_TIMEOUT", 
    "_REQUEST_TIMEOUT", 
    "_createCache"
  ], 
  "bases": [
    "web.cache.web_cache.BaseExternalCacheManager"
  ]
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### account_helpers.offers.cache.CdnResourcesCache._createCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.CdnResourcesCache"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### account_helpers.offers.cache.ExternalCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_createManifest", 
    "_lobbyCtx", 
    "_offersProvider", 
    "get"
  ], 
  "bases": [
    "web.cache.web_cache.BaseExternalCache"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.ExternalCache._createManifest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ExternalCache"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.ExternalCache.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ExternalCache"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.ILobbyContext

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

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Battle Logic, Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Battle Logic, Localization and Text, Store and Purchases

### account_helpers.offers.cache.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.ILobbyContext"
}

**Additional Topics:** Localization and Text, Store and Purchases

### account_helpers.offers.cache.IOffersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider"
}

**Additional Topics:** File System and Packages, Resources and Configuration, Store and Purchases

### account_helpers.offers.cache.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### account_helpers.offers.cache.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.offers.cache.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.cache.IOffersDataProvider"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache._CDN_CACHE_DIR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offers_cache

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache._CDN_WORKERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache._logger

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

**Additional Topics:** Logging and Diagnostics, Store and Purchases

### account_helpers.offers.cache.createManifestRecord

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### account_helpers.offers.cache.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

## Relationships

- account_helpers.offers.cache.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.offers.cache.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.cache.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.cache.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.cache.IOffersDataProvider.stop (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.cache.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.cache.IOffersDataProvider.update (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.cache.IOffersDataProvider.fini (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.cache.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.cache.IOffersDataProvider.getOffer (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.cache.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.cache.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.cache.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.cache.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.cache.IOffersDataProvider.init (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider - **DECLARES_PROPERTY** -> account_helpers.offers.cache.IOffersDataProvider.isSynced (Runtime property descriptor)
- account_helpers.offers.cache.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.cache.IOffersDataProvider.start (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.cache.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.cache.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.cache.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.cache.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- account_helpers.offers.cache.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.cache.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- account_helpers.offers.cache - **IMPORTS** -> logging (Runtime module namespace reference)
- account_helpers.offers.cache.BaseExternalCacheManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.offers.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCacheManager.load (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCacheManager._sync (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCacheManager._onResponse (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCacheManager.get (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCacheManager._createCache (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCacheManager.sync (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager - **DECLARES_PROPERTY** -> account_helpers.offers.cache.BaseExternalCacheManager.isSyncing (Runtime property descriptor)
- account_helpers.offers.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCacheManager._destroyCache (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCacheManager._load (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCacheManager._sendResult (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCacheManager._onTimeout (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCacheManager._registerCaller (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager - **DECLARES_PROPERTY** -> account_helpers.offers.cache.BaseExternalCacheManager.isSynced (Runtime property descriptor)
- account_helpers.offers.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCacheManager._createCacheInstance (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCacheManager.restart (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCacheManager._sendResultToCallers (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCacheManager - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCacheManager.destroy (Runtime class dictionary)
- account_helpers.offers.cache.ExternalCache - **INHERITS** -> web.cache.web_cache.BaseExternalCache (Runtime class __bases__)
- account_helpers.offers.cache.ExternalCache - **DECLARES_METHOD** -> account_helpers.offers.cache.ExternalCache._createManifest (Runtime class dictionary)
- account_helpers.offers.cache.ExternalCache - **DECLARES_METHOD** -> account_helpers.offers.cache.ExternalCache.get (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache - **INHERITS** -> web.cache.web_cache.WebExternalCache (Runtime class __bases__)
- account_helpers.offers.cache.BaseExternalCache - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCache._createManifest (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCache.prefetchEnd (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache - **DECLARES_PROPERTY** -> account_helpers.offers.cache.BaseExternalCache.syncing (Runtime property descriptor)
- account_helpers.offers.cache.BaseExternalCache - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCache._onConfigSaved (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCache.prefetchStart (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCache.close (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache - **DECLARES_PROPERTY** -> account_helpers.offers.cache.BaseExternalCache.synced (Runtime property descriptor)
- account_helpers.offers.cache.BaseExternalCache - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCache._prefetchEnd (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCache.getLoaded (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCache._onTimeout (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCache._onResourceStored (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCache._onResourceLoaded (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCache._cancelSync (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCache._onManifestParsingFailed (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCache.decodeConfig (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCache._onConfigLoaded (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCache._prepareToUpdate (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCache._onManifestDownloadFailed (Runtime class dictionary)
- account_helpers.offers.cache.BaseExternalCache - **DECLARES_METHOD** -> account_helpers.offers.cache.BaseExternalCache._startSync (Runtime class dictionary)
- account_helpers.offers.cache - **IMPORTS** -> future.moves.urllib.parse (Runtime module namespace reference)
- account_helpers.offers.cache - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- account_helpers.offers.cache.CdnResourcesCache - **INHERITS** -> web.cache.web_cache.BaseExternalCacheManager (Runtime class __bases__)
- account_helpers.offers.cache.CdnResourcesCache - **DECLARES_METHOD** -> account_helpers.offers.cache.CdnResourcesCache._createCache (Runtime class dictionary)
- account_helpers.offers.cache - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.offers.cache.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.getCredentials (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.getRegionCode (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.getServerSettings (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_PROPERTY** -> account_helpers.offers.cache.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.isAccountComplete (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.getPeripheryName (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.setCredentials (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.update (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.setServerSettings (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.setAccountComplete (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.getBattlesCount (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.clear (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.getGuiCtx (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_PROPERTY** -> account_helpers.offers.cache.ILobbyContext.collectUiStats (Runtime property descriptor)
- account_helpers.offers.cache.ILobbyContext - **DECLARES_METHOD** -> account_helpers.offers.cache.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- account_helpers.offers.cache - **IMPORTS** -> typing (Runtime module namespace reference)