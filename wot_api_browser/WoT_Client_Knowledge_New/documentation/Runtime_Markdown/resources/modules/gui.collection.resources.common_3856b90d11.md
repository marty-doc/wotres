# gui.collection.resources.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Resources and Configuration
- **Identifier:** REPL://module/gui.collection.resources.common
- **Objects:** 54
- **Updated:** 2026-12-02 11:04:54

## Objects

### gui.collection.resources.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/collection/resources/common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CollectionsCdnCacheMgr", 
    "CollectionsLocalCacheMgr", 
    "ILobbyContext", 
    "_logger", 
    "dependency", 
    "logging", 
    "makeCacheMgr"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.common.CollectionsCdnCacheMgr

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

### gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__getExternalConfigUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.CollectionsCdnCacheMgr"
}

### gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.CollectionsCdnCacheMgr"
}

### gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__onSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.CollectionsCdnCacheMgr"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__packImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, images)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.CollectionsCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__tryToDownload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.CollectionsCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.CollectionsCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.common.CollectionsCdnCacheMgr._createCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.CollectionsCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.common.CollectionsCdnCacheMgr.getImagesPaths

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.CollectionsCdnCacheMgr"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.collection.resources.common.CollectionsCdnCacheMgr.startSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.CollectionsCdnCacheMgr"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.common.CollectionsCdnCacheMgr.stopSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.CollectionsCdnCacheMgr"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.common.CollectionsLocalCacheMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CollectionsLocalCacheMgr__IMG", 
    "_CollectionsLocalCacheMgr__packImages", 
    "getImagesPaths", 
    "startSync", 
    "stopSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.common.CollectionsLocalCacheMgr._CollectionsLocalCacheMgr__IMG

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.CollectionsLocalCacheMgr"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface

### gui.collection.resources.common.CollectionsLocalCacheMgr._CollectionsLocalCacheMgr__packImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, imagesIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.CollectionsLocalCacheMgr"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.resources.common.CollectionsLocalCacheMgr.getImagesPaths

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.CollectionsLocalCacheMgr"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.collection.resources.common.CollectionsLocalCacheMgr.startSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.CollectionsLocalCacheMgr"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.common.CollectionsLocalCacheMgr.stopSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.CollectionsLocalCacheMgr"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.common.ILobbyContext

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

### gui.collection.resources.common.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.common.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.collection.resources.common.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

### gui.collection.resources.common.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

### gui.collection.resources.common.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.resources.common.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.collection.resources.common._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.collection.resources.common.makeCacheMgr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.collection.resources.common - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.collection.resources.common.CollectionsCdnCacheMgr - **INHERITS** -> web.cache.web_cache.BaseExternalCacheManager (Runtime class __bases__)
- gui.collection.resources.common.CollectionsCdnCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__update (Runtime class dictionary)
- gui.collection.resources.common.CollectionsCdnCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__packImages (Runtime class dictionary)
- gui.collection.resources.common.CollectionsCdnCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__tryToDownload (Runtime class dictionary)
- gui.collection.resources.common.CollectionsCdnCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.common.CollectionsCdnCacheMgr._createCache (Runtime class dictionary)
- gui.collection.resources.common.CollectionsCdnCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__getExternalConfigUrl (Runtime class dictionary)
- gui.collection.resources.common.CollectionsCdnCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__onServerSettingsChanged (Runtime class dictionary)
- gui.collection.resources.common.CollectionsCdnCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.common.CollectionsCdnCacheMgr._CollectionsCdnCacheMgr__onSynced (Runtime class dictionary)
- gui.collection.resources.common.CollectionsCdnCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.common.CollectionsCdnCacheMgr.getImagesPaths (Runtime class dictionary)
- gui.collection.resources.common.CollectionsCdnCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.common.CollectionsCdnCacheMgr.stopSync (Runtime class dictionary)
- gui.collection.resources.common.CollectionsCdnCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.common.CollectionsCdnCacheMgr.startSync (Runtime class dictionary)
- gui.collection.resources.common - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.collection.resources.common - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.collection.resources.common.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_PROPERTY** -> gui.collection.resources.common.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.update (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.clear (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.collection.resources.common.ILobbyContext - **DECLARES_PROPERTY** -> gui.collection.resources.common.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.collection.resources.common.ILobbyContext - **DECLARES_METHOD** -> gui.collection.resources.common.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.collection.resources.common.CollectionsLocalCacheMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.collection.resources.common.CollectionsLocalCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.common.CollectionsLocalCacheMgr.getImagesPaths (Runtime class dictionary)
- gui.collection.resources.common.CollectionsLocalCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.common.CollectionsLocalCacheMgr._CollectionsLocalCacheMgr__IMG (Runtime class dictionary)
- gui.collection.resources.common.CollectionsLocalCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.common.CollectionsLocalCacheMgr.stopSync (Runtime class dictionary)
- gui.collection.resources.common.CollectionsLocalCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.common.CollectionsLocalCacheMgr.startSync (Runtime class dictionary)
- gui.collection.resources.common.CollectionsLocalCacheMgr - **DECLARES_METHOD** -> gui.collection.resources.common.CollectionsLocalCacheMgr._CollectionsLocalCacheMgr__packImages (Runtime class dictionary)