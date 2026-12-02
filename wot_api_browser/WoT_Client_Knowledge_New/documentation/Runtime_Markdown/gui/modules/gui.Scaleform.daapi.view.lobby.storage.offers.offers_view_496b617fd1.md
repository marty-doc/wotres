# gui.Scaleform.daapi.view.lobby.storage.offers.offers_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.storage.offers.offers_view
- **Objects:** 101
- **Updated:** 2026-12-02 11:02:05

## Objects

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/storage/offers/offers_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "CachePrefetchResult", 
    "DateTimeFormatsEnum", 
    "ILobbyContext", 
    "IOffersDataProvider", 
    "IOffersNovelty", 
    "R", 
    "ResMgr", 
    "StorageCategoryOffersView", 
    "StorageCategoryOffersViewMeta", 
    "Waiting", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "createStorageDefVO", 
    "dependency", 
    "event_dispatcher", 
    "getRegionalDateTime", 
    "showOfferGiftsWindow", 
    "showShop", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.CachePrefetchResult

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

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.DateTimeFormatsEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "DAYMONTHABBREVIATED", 
    "DAYMONTHABBREVIATEDTIME", 
    "DAYMONTHFULL", 
    "DAYMONTHFULLTIME", 
    "DAYMONTHNUMERIC", 
    "FULLDATE", 
    "FULLDATETIME", 
    "FULLTIME", 
    "SHORTDATE", 
    "SHORTDATETIME", 
    "SHORTTIME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.DateTimeFormatsEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.DateTimeFormatsEnum"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider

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

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersNovelty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "saveAsSeen"
  ], 
  "bases": [
    "skeletons.gui.INovelty"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersNovelty.saveAsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersNovelty"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_StorageCategoryOffersView__onServerSettingsChange", 
    "_dispose", 
    "_getVO", 
    "_getVoList", 
    "_lobbyContext", 
    "_offersNovelty", 
    "_offersProvider", 
    "_onOffersUpdated", 
    "_populate", 
    "_syncOffers", 
    "_update", 
    "_updateData", 
    "navigateToStore", 
    "openOfferWindow", 
    "scrolledToBottom"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.StorageCategoryOffersViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView._StorageCategoryOffersView__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView._getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView._getVoList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView._onOffersUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView._syncOffers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView._updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView.navigateToStore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView.openOfferWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView.scrolledToBottom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "navigateToStore", 
    "openOfferWindow"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersViewMeta.navigateToStore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersViewMeta"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersViewMeta.openOfferWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting"
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.createStorageDefVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.getRegionalDateTime

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.showOfferGiftsWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersNovelty - **INHERITS** -> skeletons.gui.INovelty (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersNovelty - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersNovelty.saveAsSeen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.DateTimeFormatsEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.DateTimeFormatsEnum - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.DateTimeFormatsEnum._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView - **INHERITS** -> gui.Scaleform.daapi.view.meta.StorageCategoryOffersViewMeta.StorageCategoryOffersViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView.openOfferWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView._updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView.scrolledToBottom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView.navigateToStore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView._syncOffers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView._onOffersUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView._getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView._StorageCategoryOffersView__onServerSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersView._getVoList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.cancelCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.isOpened (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.rollback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.isResumeLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.snapshort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.close (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.resume (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.isSuspended (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.suspend (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.getWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting.getWaitingView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.CachePrefetchResult - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersViewMeta.openOfferWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.offers.offers_view.StorageCategoryOffersViewMeta.navigateToStore (Runtime class dictionary)