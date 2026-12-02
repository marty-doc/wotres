# gui.impl.lobby.offers.offer_gift_dialog

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.offers.offer_gift_dialog
- **Objects:** 173
- **Updated:** 2026-12-02 11:12:45

## Objects

### gui.impl.lobby.offers.offer_gift_dialog

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/offers/offer_gift_dialog.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "DialogButtons", 
    "DialogPricesContent", 
    "ILobbyContext", 
    "IOffersDataProvider", 
    "OfferEventData", 
    "OfferGift", 
    "OffersDialogWindowMixin", 
    "OffersPureDialogWindow", 
    "OffersSimpleDialogWindow", 
    "PureDialogBuilder", 
    "PureDialogWindow", 
    "R", 
    "RENT_VALUE_DESCR_BY_TYPE", 
    "RentType", 
    "STORAGE_CONSTANTS", 
    "SimpleDialogBuilder", 
    "SimpleDialogWindow", 
    "_OffersPureDialogBuilder", 
    "_OffersSimpleDialogBuilder", 
    "_logger", 
    "backport", 
    "dependency", 
    "logging", 
    "makeOfferGiftDialog", 
    "partial", 
    "text_styles"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.DialogButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_DialogPricesContent__iconAdditionalCost", 
    "_DialogPricesContent__iconMainCost", 
    "_DialogPricesContent__labelAdditionalCost", 
    "_DialogPricesContent__labelMainCost", 
    "_DialogPricesContent__labelTotalCost", 
    "_DialogPricesContent__totalCost", 
    "_DialogPricesContent__valueAdditionalCost", 
    "_DialogPricesContent__valueMainCost", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "createToolTipContent", 
    "setData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.dialog_window.DialogContent"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, valueMainCost, iconMainCost, labelMainCost, valueAdditionalCost, iconAdditionalCost, labelAdditionalCost, totalCost, labelTotalCost)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent"
}

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider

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

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_data", 
    "_id", 
    "_itemsCache", 
    "_langCode", 
    "_offersProvider", 
    "_receivedGifts", 
    "_tokensCache", 
    "availableGifts", 
    "availableGiftsCount", 
    "availableTokens", 
    "cdnBannerLogoPath", 
    "cdnGiftsBackgroundPath", 
    "cdnGiftsTokenImgPath", 
    "cdnLocFilePath", 
    "cdnLogoPath", 
    "cdnSignBigImgPath", 
    "cdnSignSmallImgPath", 
    "clicksCount", 
    "expiration", 
    "getAllGifts", 
    "getFinishTime", 
    "getFinishTimeLeft", 
    "getFirstGift", 
    "getGift", 
    "getGiftAvailableCount", 
    "giftToken", 
    "giftTokenCount", 
    "id", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isOutOfDate", 
    "isOutOfLimit", 
    "priority", 
    "showBanner", 
    "showInGUI", 
    "showPrice", 
    "showWhenZeroCurrency", 
    "token"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData._receivedGifts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData._tokensCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.availableGifts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.availableGiftsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.availableTokens

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnBannerLogoPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnGiftsBackgroundPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnGiftsTokenImgPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnLocFilePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnLogoPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnSignBigImgPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnSignSmallImgPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.clicksCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.expiration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getAllGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getFinishTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getFirstGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, giftID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getGiftAvailableCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, giftID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.giftToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.giftTokenCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.isOfferAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.isOfferUnlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.isOutOfDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.isOutOfLimit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.priority

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.showBanner

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.showInGUI

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.showPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.showWhenZeroCurrency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferEventData"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_langCode", 
    "bonus", 
    "bonusType", 
    "bonuses", 
    "buttonLabel", 
    "cdnIconPath", 
    "cdnImagePath", 
    "cdnLocFilePath", 
    "description", 
    "fromCdn", 
    "giftCount", 
    "highlight", 
    "icon", 
    "id", 
    "inventoryCount", 
    "isDisabled", 
    "isVehicle", 
    "isWithSlotBonus", 
    "limit", 
    "nationFlag", 
    "price", 
    "rawBonuses", 
    "rentType", 
    "rentValue", 
    "title"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.bonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.bonusType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.buttonLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.cdnIconPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.cdnImagePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.cdnLocFilePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.fromCdn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.giftCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.highlight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.inventoryCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.isVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.isWithSlotBonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.limit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.nationFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.rawBonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.rentType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.rentValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OfferGift.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OfferGift"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_OffersDialogWindowMixin__close", 
    "_OffersDialogWindowMixin__onServerSettingsChange", 
    "_OffersDialogWindowMixin__updatePrice", 
    "_finalize", 
    "_getResultData", 
    "_initialize", 
    "_lobbyContext", 
    "_offersProvider", 
    "_onOffersUpdated"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._OffersDialogWindowMixin__close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin"
}

### gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._OffersDialogWindowMixin__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin"
}

### gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._OffersDialogWindowMixin__updatePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin"
}

### gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin"
}

### gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._getResultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin"
}

### gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin"
}

### gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._onOffersUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin"
}

### gui.impl.lobby.offers.offer_gift_dialog.OffersPureDialogWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin", 
    "gui.impl.pub.pure_dialog_window.PureDialogWindow"
  ]
}

### gui.impl.lobby.offers.offer_gift_dialog.OffersSimpleDialogWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin", 
    "gui.impl.pub.simple_dialog_window.SimpleDialogWindow"
  ]
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_PureDialogBuilder__appLoader", 
    "_PureDialogBuilder__backImg", 
    "_PureDialogBuilder__buttons", 
    "_PureDialogBuilder__checkboxCheckedByDefault", 
    "_PureDialogBuilder__checkboxLabel", 
    "_PureDialogBuilder__flags", 
    "_PureDialogBuilder__formattedTitle", 
    "_PureDialogBuilder__icon", 
    "_PureDialogBuilder__preset", 
    "_PureDialogBuilder__showBalance", 
    "_PureDialogBuilder__title", 
    "_PureDialogBuilder__titleArgs", 
    "_windowClass", 
    "addButton", 
    "build", 
    "buildInLobby", 
    "setBackImg", 
    "setCheckboxDefaultValue", 
    "setCheckboxLabel", 
    "setFlags", 
    "setFormattedTitle", 
    "setIcon", 
    "setPreset", 
    "setShowBalance", 
    "setTitle", 
    "setTitleArgs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.addButton

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.buildInLobby

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setBackImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, image)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setCheckboxDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setCheckboxLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, checkboxLabel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setFormattedTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formattedTitle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setShowBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showBalance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, title)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setTitleArgs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_addArgsOfModel", 
    "_addArgsOfString", 
    "_getResultData", 
    "addButton", 
    "setBackground", 
    "setFormattedTitle", 
    "setIcon", 
    "setTitle"
  ], 
  "bases": [
    "gui.impl.pub.dialog_window.DialogWindow"
  ]
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow._addArgsOfModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arrModel, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow"
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow._addArgsOfString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arrModel, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow"
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow._getResultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow"
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow.addButton

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow"
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow.setBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, backImg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow"
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow.setFormattedTitle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow"
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow"
}

### gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow.setTitle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow"
}

### gui.impl.lobby.offers.offer_gift_dialog.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.RentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLES_RENT", 
    "NO_RENT", 
    "SEASON_CYCLE_RENT", 
    "SEASON_RENT", 
    "TELECOM_RENT", 
    "TIME_RENT", 
    "WINS_RENT", 
    "WOTPLUS_RENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.STORAGE_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "BLUEPRINTS", 
    "BLUEPRINTS_VIEW", 
    "CUSTOMIZATION", 
    "CUSTOMIZATION_VIEW", 
    "FOR_SELL", 
    "FOR_SELL_VIEW", 
    "INVENTORY_TAB_ALL", 
    "INVENTORY_TAB_CONSUMABLE", 
    "INVENTORY_TAB_CREW_BOOKS", 
    "INVENTORY_TAB_EQUIPMENT", 
    "INVENTORY_TAB_MODULES", 
    "INVENTORY_TAB_SHELLS", 
    "IN_HANGAR", 
    "IN_HANGAR_ALL_VEHICLES_TAB", 
    "IN_HANGAR_RENT_VEHICLES_TAB", 
    "IN_HANGAR_RESTORE_VEHICLES_TAB", 
    "IN_HANGAR_VIEW", 
    "OFFERS", 
    "OFFERS_VIEW", 
    "PERSONAL_RESERVES", 
    "PERSONAL_RESERVES_VIEW", 
    "SESSION_TIMEOUT", 
    "STORAGE", 
    "STORAGE_CONSUMABLES_TAB", 
    "STORAGE_CREW_BOOKS_TAB", 
    "STORAGE_DEVICES_TAB", 
    "STORAGE_MODULES_TAB", 
    "STORAGE_REGULAR_ITEMS_TAB", 
    "STORAGE_SHELLS_TAB", 
    "STORAGE_VIEW", 
    "VEHICLES_TAB_ALL", 
    "VEHICLES_TAB_RENT", 
    "VEHICLES_TAB_RESTORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SimpleDialogBuilder__formattedMessage", 
    "_SimpleDialogBuilder__message", 
    "_SimpleDialogBuilder__messageArgs", 
    "build", 
    "setFormattedMessage", 
    "setMessage", 
    "setMessageArgs"
  ], 
  "bases": [
    "gui.impl.dialogs.builders.PureDialogBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder.setFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formattedMessage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder.setMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder.setMessageArgs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "contentViewModel", 
    "setFormattedMessage", 
    "setMessage"
  ], 
  "bases": [
    "gui.impl.pub.pure_dialog_window.PureDialogWindow"
  ]
}

### gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow.contentViewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow"
}

### gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow.setFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow"
}

### gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow.setMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow"
}

### gui.impl.lobby.offers.offer_gift_dialog._OffersPureDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_offersProvider", 
    "title"
  ], 
  "bases": [
    "gui.impl.dialogs.builders.PureDialogBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog._OffersPureDialogBuilder.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog._OffersPureDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog._OffersSimpleDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_offersProvider", 
    "description", 
    "title"
  ], 
  "bases": [
    "gui.impl.dialogs.builders.SimpleDialogBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog._OffersSimpleDialogBuilder.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog._OffersSimpleDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog._OffersSimpleDialogBuilder.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gift_dialog._OffersSimpleDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.makeOfferGiftDialog

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gift_dialog.partial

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

**Additional Topics:** Equipment and Consumables, Store and Purchases

## Relationships

- gui.impl.lobby.offers.offer_gift_dialog.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._finalize (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._OffersDialogWindowMixin__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._getResultData (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._OffersDialogWindowMixin__close (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._onOffersUpdated (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._initialize (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin._OffersDialogWindowMixin__updatePrice (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.stop (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.update (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.fini (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.init (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.start (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.STORAGE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent - **INHERITS** -> gui.impl.pub.dialog_window.DialogContent (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent.setData (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.DialogPricesContent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.isOutOfDate (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.showWhenZeroCurrency (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.giftToken (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getGift (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getFirstGift (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.id (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.availableGiftsCount (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.clicksCount (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnSignBigImgPath (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnGiftsTokenImgPath (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.priority (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getAllGifts (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getGiftAvailableCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.isOfferUnlocked (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnLocFilePath (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData._tokensCache (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData._receivedGifts (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnLogoPath (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.showPrice (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.availableGifts (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.showBanner (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getFinishTimeLeft (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.showInGUI (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnBannerLogoPath (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.availableTokens (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.isOfferAvailable (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.isOutOfLimit (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.getFinishTime (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnGiftsBackgroundPath (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.giftTokenCount (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.cdnSignSmallImgPath (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.expiration (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferEventData - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferEventData.token (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow - **INHERITS** -> gui.impl.pub.dialog_window.DialogWindow (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow._addArgsOfModel (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow._addArgsOfString (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow.setTitle (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow._getResultData (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow.setFormattedTitle (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow.addButton (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow.setBackground (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.PureDialogWindow.setIcon (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow - **INHERITS** -> gui.impl.pub.pure_dialog_window.PureDialogWindow (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow.setMessage (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow.setFormattedMessage (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogWindow.contentViewModel (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog._OffersPureDialogBuilder - **INHERITS** -> gui.impl.dialogs.builders.PureDialogBuilder (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog._OffersPureDialogBuilder - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog._OffersPureDialogBuilder.title (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.offers.offer_gift_dialog.RentType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.OffersPureDialogWindow - **INHERITS** -> gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.OffersPureDialogWindow - **INHERITS** -> gui.impl.pub.pure_dialog_window.PureDialogWindow (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setTitleArgs (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setTitle (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setCheckboxDefaultValue (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setFormattedTitle (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.addButton (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setCheckboxLabel (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setFlags (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setBackImg (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.buildInLobby (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setIcon (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setShowBalance (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.build (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.PureDialogBuilder.setPreset (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog._OffersSimpleDialogBuilder - **INHERITS** -> gui.impl.dialogs.builders.SimpleDialogBuilder (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog._OffersSimpleDialogBuilder - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog._OffersSimpleDialogBuilder.description (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog._OffersSimpleDialogBuilder - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog._OffersSimpleDialogBuilder.title (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.offers.offer_gift_dialog - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.impl.lobby.offers.offer_gift_dialog.OffersSimpleDialogWindow - **INHERITS** -> gui.impl.lobby.offers.offer_gift_dialog.OffersDialogWindowMixin (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.OffersSimpleDialogWindow - **INHERITS** -> gui.impl.pub.simple_dialog_window.SimpleDialogWindow (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder - **INHERITS** -> gui.impl.dialogs.builders.PureDialogBuilder (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder.build (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder.setMessage (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder.setMessageArgs (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.SimpleDialogBuilder.setFormattedMessage (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.buttonLabel (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.description (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.bonus (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.price (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.fromCdn (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.rentType (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.rentValue (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.isVehicle (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.bonusType (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.id (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.icon (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.title (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.isDisabled (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.giftCount (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.nationFlag (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.cdnImagePath (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.bonuses (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.limit (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.inventoryCount (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.cdnIconPath (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.highlight (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.rawBonuses (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.isWithSlotBonus (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gift_dialog.OfferGift - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gift_dialog.OfferGift.cdnLocFilePath (Runtime property descriptor)