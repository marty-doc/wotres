# gui.platform.catalog_service.controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.platform.catalog_service.controller
- **Objects:** 111
- **Updated:** 2026-12-02 11:14:54

## Objects

### gui.platform.catalog_service.controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/catalog_service/controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "BigWorld", 
    "Currency", 
    "ILobbyContext", 
    "IPurchaseCache", 
    "PurchaseCache", 
    "TOKEN_ENTITLEMENT_PREFIX", 
    "WebDownloader", 
    "_DEFAULT_SYNC_TIMEOUT", 
    "_DisplayWays", 
    "_ProductExtraData", 
    "_PurchaseDescriptor", 
    "_PurchasePackage", 
    "_TokenDescriptor", 
    "_WORKERS_LIMIT", 
    "_getEmptyDescriptor", 
    "_logger", 
    "adisp", 
    "dependency", 
    "getLanguageCode", 
    "json", 
    "listitems", 
    "logging", 
    "namedtuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.platform.catalog_service.controller.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.platform.catalog_service.controller.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.Currency"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### gui.platform.catalog_service.controller.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.platform.catalog_service.controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.platform.catalog_service.controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.platform.catalog_service.controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.platform.catalog_service.controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.platform.catalog_service.controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.platform.catalog_service.controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.platform.catalog_service.controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.platform.catalog_service.controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.IPurchaseCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "canBeRequestedFromProduct", 
    "fini", 
    "getCachedPurchase", 
    "getProductCode", 
    "init", 
    "requestPurchaseByID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.catalog_service.controller.IPurchaseCache.canBeRequestedFromProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.IPurchaseCache"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Equipment and Consumables, User Interface

### gui.platform.catalog_service.controller.IPurchaseCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.IPurchaseCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.catalog_service.controller.IPurchaseCache.getCachedPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.IPurchaseCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.catalog_service.controller.IPurchaseCache.getProductCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.IPurchaseCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller.IPurchaseCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.IPurchaseCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.catalog_service.controller.IPurchaseCache.requestPurchaseByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.IPurchaseCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.catalog_service.controller.PurchaseCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_PurchaseCache__constructFullUrl", 
    "_PurchaseCache__lobbyContext", 
    "canBeRequestedFromProduct", 
    "fini", 
    "getCachedPurchase", 
    "getProductCode", 
    "init", 
    "requestPurchaseByID"
  ], 
  "bases": [
    "skeletons.gui.platform.catalog_service_controller.IPurchaseCache"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.catalog_service.controller.PurchaseCache._PurchaseCache__constructFullUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, productCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.PurchaseCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.catalog_service.controller.PurchaseCache.canBeRequestedFromProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.PurchaseCache"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Equipment and Consumables, User Interface

### gui.platform.catalog_service.controller.PurchaseCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.PurchaseCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.catalog_service.controller.PurchaseCache.getCachedPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, productCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.PurchaseCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.catalog_service.controller.PurchaseCache.getProductCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, metaData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.PurchaseCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller.PurchaseCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.PurchaseCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.catalog_service.controller.PurchaseCache.requestPurchaseByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.PurchaseCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.catalog_service.controller.TOKEN_ENTITLEMENT_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

token_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller.WebDownloader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller.WebDownloader._WebDownloader__onDownload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, callback, data, lastModified, expires)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.WebDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller.WebDownloader.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.WebDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller.WebDownloader.download

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.WebDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller.WebDownloader.downloadLowPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.WebDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller.WebDownloader.setPause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller.WebDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller.WebDownloader.stopped

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.catalog_service.controller.WebDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller._DEFAULT_SYNC_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

180

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller._DisplayWays

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_DisplayWays(showNotification, showAwardScreen)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "showAwardScreen", 
    "showNotification"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.platform.catalog_service.controller._DisplayWays._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._DisplayWays"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller._DisplayWays._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _DisplayWays object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._DisplayWays"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller._DisplayWays._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _DisplayWays object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._DisplayWays"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller._DisplayWays.showAwardScreen

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.catalog_service.controller._DisplayWays"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.platform.catalog_service.controller._DisplayWays.showNotification

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.catalog_service.controller._DisplayWays"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Social Features and Communication

### gui.platform.catalog_service.controller._ProductExtraData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_EXTRA_ENTITLEMENTS", 
    "_MAX_ORDER_INDEX", 
    "_ProductExtraData__addItem", 
    "_ProductExtraData__getField", 
    "_SPECIAL_CURRENCIES", 
    "iterItems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller._ProductExtraData._ProductExtraData__addItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeOrder, incomeItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._ProductExtraData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller._ProductExtraData._ProductExtraData__getField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target, key, default)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._ProductExtraData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller._ProductExtraData.iterItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._ProductExtraData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller._PurchaseDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_PurchaseDescriptor__currencies", 
    "_PurchaseDescriptor__displayWays", 
    "_PurchaseDescriptor__entitlements", 
    "_PurchaseDescriptor__extractValue", 
    "_PurchaseDescriptor__getDataValueByName", 
    "_PurchaseDescriptor__getMetadataDisplayWays", 
    "_PurchaseDescriptor__getMetadataValueByName", 
    "_PurchaseDescriptor__iconID", 
    "_PurchaseDescriptor__isEntitlementsInvalid", 
    "_PurchaseDescriptor__mainAmount", 
    "_PurchaseDescriptor__metadataWot", 
    "_PurchaseDescriptor__productExtraData", 
    "_PurchaseDescriptor__productName", 
    "_PurchaseDescriptor__titleID", 
    "_PurchaseDescriptor__tokens", 
    "destroy", 
    "getDisplayWays", 
    "getEntitlements", 
    "getExtraData", 
    "getIconID", 
    "getMainAmount", 
    "getProductName", 
    "getTitleID", 
    "getTokenData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.catalog_service.controller._PurchaseDescriptor._PurchaseDescriptor__extractValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.catalog_service.controller._PurchaseDescriptor._PurchaseDescriptor__getDataValueByName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.catalog_service.controller._PurchaseDescriptor._PurchaseDescriptor__getMetadataDisplayWays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.catalog_service.controller._PurchaseDescriptor._PurchaseDescriptor__getMetadataValueByName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.catalog_service.controller._PurchaseDescriptor.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller._PurchaseDescriptor.getDisplayWays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.catalog_service.controller._PurchaseDescriptor.getEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.catalog_service.controller._PurchaseDescriptor.getExtraData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller._PurchaseDescriptor.getIconID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.catalog_service.controller._PurchaseDescriptor.getMainAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.catalog_service.controller._PurchaseDescriptor.getProductName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller._PurchaseDescriptor.getTitleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.catalog_service.controller._PurchaseDescriptor.getTokenData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._PurchaseDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.catalog_service.controller._PurchasePackage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_PurchasePackage__clearDownloader", 
    "_PurchasePackage__clearTimeoutBwCbId", 
    "_PurchasePackage__notifyListeners", 
    "_PurchasePackage__onDescriptorLoaded", 
    "_PurchasePackage__onTimeout", 
    "_initDescriptor", 
    "destroy", 
    "getDescriptor", 
    "requestDescriptor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller._PurchasePackage._PurchasePackage__clearDownloader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._PurchasePackage"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, File System and Packages, User Interface

### gui.platform.catalog_service.controller._PurchasePackage._PurchasePackage__clearTimeoutBwCbId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._PurchasePackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller._PurchasePackage._PurchasePackage__notifyListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._PurchasePackage"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, File System and Packages, User Interface

### gui.platform.catalog_service.controller._PurchasePackage._PurchasePackage__onDescriptorLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._PurchasePackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller._PurchasePackage._PurchasePackage__onTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._PurchasePackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller._PurchasePackage._initDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._PurchasePackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller._PurchasePackage.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._PurchasePackage"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, File System and Packages, User Interface

### gui.platform.catalog_service.controller._PurchasePackage.getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._PurchasePackage"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller._PurchasePackage.requestDescriptor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._PurchasePackage"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, File System and Packages, User Interface

### gui.platform.catalog_service.controller._TokenDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_TokenDescriptor(imgSmall, imgBig, title, description)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "description", 
    "imgBig", 
    "imgSmall", 
    "title"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.catalog_service.controller._TokenDescriptor._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._TokenDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.catalog_service.controller._TokenDescriptor._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _TokenDescriptor object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._TokenDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.catalog_service.controller._TokenDescriptor._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _TokenDescriptor object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.controller._TokenDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.catalog_service.controller._TokenDescriptor.description

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.catalog_service.controller._TokenDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.catalog_service.controller._TokenDescriptor.imgBig

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.catalog_service.controller._TokenDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.catalog_service.controller._TokenDescriptor.imgSmall

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.catalog_service.controller._TokenDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.catalog_service.controller._TokenDescriptor.title

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.catalog_service.controller._TokenDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.catalog_service.controller._WORKERS_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller._getEmptyDescriptor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.catalog_service.controller._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Platform and System Integration

### gui.platform.catalog_service.controller.getLanguageCode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (args=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Platform and System Integration

### gui.platform.catalog_service.controller.listitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.catalog_service.controller.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- gui.platform.catalog_service.controller._PurchasePackage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.catalog_service.controller._PurchasePackage - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._PurchasePackage._initDescriptor (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchasePackage - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._PurchasePackage.getDescriptor (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchasePackage - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._PurchasePackage.requestDescriptor (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchasePackage - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._PurchasePackage._PurchasePackage__clearDownloader (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchasePackage - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._PurchasePackage._PurchasePackage__onTimeout (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchasePackage - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._PurchasePackage._PurchasePackage__notifyListeners (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchasePackage - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._PurchasePackage.destroy (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchasePackage - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._PurchasePackage._PurchasePackage__onDescriptorLoaded (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchasePackage - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._PurchasePackage._PurchasePackage__clearTimeoutBwCbId (Runtime class dictionary)
- gui.platform.catalog_service.controller._TokenDescriptor - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.platform.catalog_service.controller._TokenDescriptor - **DECLARES_PROPERTY** -> gui.platform.catalog_service.controller._TokenDescriptor.description (Runtime property descriptor)
- gui.platform.catalog_service.controller._TokenDescriptor - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._TokenDescriptor._make (Runtime class dictionary)
- gui.platform.catalog_service.controller._TokenDescriptor - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._TokenDescriptor._replace (Runtime class dictionary)
- gui.platform.catalog_service.controller._TokenDescriptor - **DECLARES_PROPERTY** -> gui.platform.catalog_service.controller._TokenDescriptor.imgSmall (Runtime property descriptor)
- gui.platform.catalog_service.controller._TokenDescriptor - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._TokenDescriptor._asdict (Runtime class dictionary)
- gui.platform.catalog_service.controller._TokenDescriptor - **DECLARES_PROPERTY** -> gui.platform.catalog_service.controller._TokenDescriptor.title (Runtime property descriptor)
- gui.platform.catalog_service.controller._TokenDescriptor - **DECLARES_PROPERTY** -> gui.platform.catalog_service.controller._TokenDescriptor.imgBig (Runtime property descriptor)
- gui.platform.catalog_service.controller._PurchaseDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.catalog_service.controller._PurchaseDescriptor - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._PurchaseDescriptor.getIconID (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._PurchaseDescriptor.getDisplayWays (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._PurchaseDescriptor.getTokenData (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._PurchaseDescriptor.getProductName (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._PurchaseDescriptor.getEntitlements (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._PurchaseDescriptor._PurchaseDescriptor__getMetadataValueByName (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._PurchaseDescriptor._PurchaseDescriptor__getDataValueByName (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._PurchaseDescriptor.getExtraData (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._PurchaseDescriptor.getTitleID (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._PurchaseDescriptor.destroy (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._PurchaseDescriptor.getMainAmount (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._PurchaseDescriptor._PurchaseDescriptor__extractValue (Runtime class dictionary)
- gui.platform.catalog_service.controller._PurchaseDescriptor - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._PurchaseDescriptor._PurchaseDescriptor__getMetadataDisplayWays (Runtime class dictionary)
- gui.platform.catalog_service.controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.platform.catalog_service.controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.platform.catalog_service.controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.update (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.clear (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.platform.catalog_service.controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.platform.catalog_service.controller.ILobbyContext - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.platform.catalog_service.controller.WebDownloader - **INHERITS** -> helpers.web.downloader.IDownloader (Runtime class __bases__)
- gui.platform.catalog_service.controller.WebDownloader - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.WebDownloader.downloadLowPriority (Runtime class dictionary)
- gui.platform.catalog_service.controller.WebDownloader - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.WebDownloader.setPause (Runtime class dictionary)
- gui.platform.catalog_service.controller.WebDownloader - **DECLARES_PROPERTY** -> gui.platform.catalog_service.controller.WebDownloader.stopped (Runtime property descriptor)
- gui.platform.catalog_service.controller.WebDownloader - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.WebDownloader.close (Runtime class dictionary)
- gui.platform.catalog_service.controller.WebDownloader - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.WebDownloader.download (Runtime class dictionary)
- gui.platform.catalog_service.controller.WebDownloader - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.WebDownloader._WebDownloader__onDownload (Runtime class dictionary)
- gui.platform.catalog_service.controller - **IMPORTS** -> adisp (Runtime module namespace reference)
- gui.platform.catalog_service.controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.platform.catalog_service.controller.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.platform.catalog_service.controller.Currency - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.Currency.currencyExternalName (Runtime class dictionary)
- gui.platform.catalog_service.controller.Currency - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.Currency.currencyInternalName (Runtime class dictionary)
- gui.platform.catalog_service.controller.Currency - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.Currency.convertExternal (Runtime class dictionary)
- gui.platform.catalog_service.controller._ProductExtraData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.catalog_service.controller._ProductExtraData - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._ProductExtraData._ProductExtraData__getField (Runtime class dictionary)
- gui.platform.catalog_service.controller._ProductExtraData - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._ProductExtraData._ProductExtraData__addItem (Runtime class dictionary)
- gui.platform.catalog_service.controller._ProductExtraData - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._ProductExtraData.iterItems (Runtime class dictionary)
- gui.platform.catalog_service.controller.IPurchaseCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.catalog_service.controller.IPurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.IPurchaseCache.fini (Runtime class dictionary)
- gui.platform.catalog_service.controller.IPurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.IPurchaseCache.getProductCode (Runtime class dictionary)
- gui.platform.catalog_service.controller.IPurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.IPurchaseCache.init (Runtime class dictionary)
- gui.platform.catalog_service.controller.IPurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.IPurchaseCache.canBeRequestedFromProduct (Runtime class dictionary)
- gui.platform.catalog_service.controller.IPurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.IPurchaseCache.getCachedPurchase (Runtime class dictionary)
- gui.platform.catalog_service.controller.IPurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.IPurchaseCache.requestPurchaseByID (Runtime class dictionary)
- gui.platform.catalog_service.controller.PurchaseCache - **INHERITS** -> skeletons.gui.platform.catalog_service_controller.IPurchaseCache (Runtime class __bases__)
- gui.platform.catalog_service.controller.PurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.PurchaseCache.getProductCode (Runtime class dictionary)
- gui.platform.catalog_service.controller.PurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.PurchaseCache.canBeRequestedFromProduct (Runtime class dictionary)
- gui.platform.catalog_service.controller.PurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.PurchaseCache.requestPurchaseByID (Runtime class dictionary)
- gui.platform.catalog_service.controller.PurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.PurchaseCache.fini (Runtime class dictionary)
- gui.platform.catalog_service.controller.PurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.PurchaseCache.init (Runtime class dictionary)
- gui.platform.catalog_service.controller.PurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.PurchaseCache.getCachedPurchase (Runtime class dictionary)
- gui.platform.catalog_service.controller.PurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.controller.PurchaseCache._PurchaseCache__constructFullUrl (Runtime class dictionary)
- gui.platform.catalog_service.controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.platform.catalog_service.controller - **IMPORTS** -> json (Runtime module namespace reference)
- gui.platform.catalog_service.controller._DisplayWays - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.platform.catalog_service.controller._DisplayWays - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._DisplayWays._make (Runtime class dictionary)
- gui.platform.catalog_service.controller._DisplayWays - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._DisplayWays._replace (Runtime class dictionary)
- gui.platform.catalog_service.controller._DisplayWays - **DECLARES_METHOD** -> gui.platform.catalog_service.controller._DisplayWays._asdict (Runtime class dictionary)
- gui.platform.catalog_service.controller._DisplayWays - **DECLARES_PROPERTY** -> gui.platform.catalog_service.controller._DisplayWays.showNotification (Runtime property descriptor)
- gui.platform.catalog_service.controller._DisplayWays - **DECLARES_PROPERTY** -> gui.platform.catalog_service.controller._DisplayWays.showAwardScreen (Runtime property descriptor)
- gui.platform.catalog_service.controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)