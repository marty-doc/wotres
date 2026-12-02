# gui.offers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.offers
- **Objects:** 92
- **Updated:** 2026-12-02 11:14:44

## Objects

### gui.offers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/offers/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "IOffersBannerController", 
    "IOffersDataProvider", 
    "IOffersNovelty", 
    "OffersBannerController", 
    "OffersDataProvider", 
    "OffersNovelty", 
    "data_provider", 
    "getOffersConfig", 
    "offers_banner_controller", 
    "offers_novelty"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.IOffersBannerController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "fini", 
    "hideBanners", 
    "init", 
    "isEnabled", 
    "onHideBanners", 
    "onShowBanners", 
    "showBanners"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.offers.IOffersBannerController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersBannerController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.offers.IOffersBannerController.hideBanners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersBannerController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.offers.IOffersBannerController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersBannerController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.offers.IOffersBannerController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersBannerController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.offers.IOffersBannerController.showBanners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersBannerController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.offers.IOffersDataProvider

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

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersDataProvider"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, User Interface, Store and Purchases

### gui.offers.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.offers.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.IOffersNovelty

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

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.IOffersNovelty.saveAsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.IOffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersBannerController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_OffersBannerController__hasNotSeenOffers", 
    "_OffersBannerController__iNotSeenOffers", 
    "_OffersBannerController__isHangarViewLoaded", 
    "_OffersBannerController__limitedUIController", 
    "_OffersBannerController__subscribeLui", 
    "_OffersBannerController__unsubscribeLui", 
    "_appLoader", 
    "_connMgr", 
    "_loadBanners", 
    "_lobbyContext", 
    "_offersProvider", 
    "_onConnected", 
    "_onServerSettingsChanged", 
    "_serverSettings", 
    "fini", 
    "hideBanners", 
    "init", 
    "isEnabled", 
    "showBanners"
  ], 
  "bases": [
    "skeletons.gui.offers.IOffersBannerController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.offers.OffersBannerController._OffersBannerController__hasNotSeenOffers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersBannerController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.offers.OffersBannerController._OffersBannerController__iNotSeenOffers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersBannerController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.offers.OffersBannerController._OffersBannerController__isHangarViewLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.OffersBannerController"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage, Store and Purchases

### gui.offers.OffersBannerController._OffersBannerController__subscribeLui

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersBannerController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### gui.offers.OffersBannerController._OffersBannerController__unsubscribeLui

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersBannerController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### gui.offers.OffersBannerController._loadBanners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersBannerController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.offers.OffersBannerController._onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersBannerController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.offers.OffersBannerController._onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersBannerController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Resources and Configuration

### gui.offers.OffersBannerController._serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.OffersBannerController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Resources and Configuration

### gui.offers.OffersBannerController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersBannerController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.offers.OffersBannerController.hideBanners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersBannerController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.offers.OffersBannerController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersBannerController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.offers.OffersBannerController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersBannerController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.offers.OffersBannerController.showBanners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersBannerController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.offers.OffersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_OffersDataProvider__iAvailableOffersByToken", 
    "_checkAvailableOffersChanged", 
    "_connMgr", 
    "_ioffers", 
    "_itemsCache", 
    "_lobbyContext", 
    "_makeOffer", 
    "_notify", 
    "_onConnected", 
    "_onDisconnected", 
    "_onServerSettingsChange", 
    "_onServerSettingsChanged", 
    "_readyToNotify", 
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
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "skeletons.gui.offers.IOffersDataProvider"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersDataProvider._OffersDataProvider__iAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersDataProvider._checkAvailableOffersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersDataProvider._ioffers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersDataProvider._makeOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersDataProvider._notify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.offers.OffersDataProvider._onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersDataProvider._onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersDataProvider._onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.OffersDataProvider._onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.OffersDataProvider._readyToNotify

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.offers.OffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.OffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** Resources and Configuration, User Interface, Store and Purchases

### gui.offers.OffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.offers.OffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersNovelty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_OffersNovelty__clearNotActiveOffers", 
    "_OffersNovelty__getViewedOffers", 
    "_OffersNovelty__setViewedOffers", 
    "_OffersNovelty__updateNewOffers", 
    "_OffersNovelty__updateNovelty", 
    "_connMgr", 
    "_lobbyContext", 
    "_offersProvider", 
    "_onConnected", 
    "_onServerSettingsChanged", 
    "_serverSettings", 
    "fini", 
    "init", 
    "noveltyCount", 
    "saveAsSeen", 
    "setAsSeen", 
    "showNovelty"
  ], 
  "bases": [
    "skeletons.gui.offers.IOffersNovelty"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersNovelty._OffersNovelty__clearNotActiveOffers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersNovelty._OffersNovelty__getViewedOffers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersNovelty._OffersNovelty__setViewedOffers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (viewedOffers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersNovelty._OffersNovelty__updateNewOffers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersNovelty._OffersNovelty__updateNovelty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersNovelty._onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersNovelty._onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersNovelty"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.OffersNovelty._serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.OffersNovelty"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.OffersNovelty.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersNovelty.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersNovelty.noveltyCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersNovelty.saveAsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersNovelty.setAsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.OffersNovelty.showNovelty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.getOffersConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases

## Relationships

- gui.offers.OffersDataProvider - **INHERITS** -> skeletons.gui.offers.IOffersDataProvider (Runtime class __bases__)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider._notify (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider.fini (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider.getOffer (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider._OffersDataProvider__iAvailableOffersByToken (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider._ioffers (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_PROPERTY** -> gui.offers.OffersDataProvider._readyToNotify (Runtime property descriptor)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider._onConnected (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider.init (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider.start (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider._onServerSettingsChanged (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider._makeOffer (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider.stop (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider.update (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider._onDisconnected (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider._onServerSettingsChange (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_PROPERTY** -> gui.offers.OffersDataProvider.isSynced (Runtime property descriptor)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.offers.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.OffersDataProvider._checkAvailableOffersChanged (Runtime class dictionary)
- gui.offers.IOffersNovelty - **INHERITS** -> skeletons.gui.INovelty (Runtime class __bases__)
- gui.offers.IOffersNovelty - **DECLARES_METHOD** -> gui.offers.IOffersNovelty.saveAsSeen (Runtime class dictionary)
- gui.offers - **IMPORTS** -> gui.offers.offers_novelty (Runtime module namespace reference)
- gui.offers.IOffersBannerController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.offers.IOffersBannerController - **DECLARES_METHOD** -> gui.offers.IOffersBannerController.fini (Runtime class dictionary)
- gui.offers.IOffersBannerController - **DECLARES_METHOD** -> gui.offers.IOffersBannerController.showBanners (Runtime class dictionary)
- gui.offers.IOffersBannerController - **DECLARES_METHOD** -> gui.offers.IOffersBannerController.isEnabled (Runtime class dictionary)
- gui.offers.IOffersBannerController - **DECLARES_METHOD** -> gui.offers.IOffersBannerController.init (Runtime class dictionary)
- gui.offers.IOffersBannerController - **DECLARES_METHOD** -> gui.offers.IOffersBannerController.hideBanners (Runtime class dictionary)
- gui.offers.OffersBannerController - **INHERITS** -> skeletons.gui.offers.IOffersBannerController (Runtime class __bases__)
- gui.offers.OffersBannerController - **DECLARES_METHOD** -> gui.offers.OffersBannerController.showBanners (Runtime class dictionary)
- gui.offers.OffersBannerController - **DECLARES_METHOD** -> gui.offers.OffersBannerController._onServerSettingsChanged (Runtime class dictionary)
- gui.offers.OffersBannerController - **DECLARES_METHOD** -> gui.offers.OffersBannerController.fini (Runtime class dictionary)
- gui.offers.OffersBannerController - **DECLARES_METHOD** -> gui.offers.OffersBannerController._OffersBannerController__unsubscribeLui (Runtime class dictionary)
- gui.offers.OffersBannerController - **DECLARES_PROPERTY** -> gui.offers.OffersBannerController._serverSettings (Runtime property descriptor)
- gui.offers.OffersBannerController - **DECLARES_METHOD** -> gui.offers.OffersBannerController._loadBanners (Runtime class dictionary)
- gui.offers.OffersBannerController - **DECLARES_METHOD** -> gui.offers.OffersBannerController._OffersBannerController__iNotSeenOffers (Runtime class dictionary)
- gui.offers.OffersBannerController - **DECLARES_METHOD** -> gui.offers.OffersBannerController._OffersBannerController__subscribeLui (Runtime class dictionary)
- gui.offers.OffersBannerController - **DECLARES_METHOD** -> gui.offers.OffersBannerController.isEnabled (Runtime class dictionary)
- gui.offers.OffersBannerController - **DECLARES_PROPERTY** -> gui.offers.OffersBannerController._OffersBannerController__isHangarViewLoaded (Runtime property descriptor)
- gui.offers.OffersBannerController - **DECLARES_METHOD** -> gui.offers.OffersBannerController.init (Runtime class dictionary)
- gui.offers.OffersBannerController - **DECLARES_METHOD** -> gui.offers.OffersBannerController.hideBanners (Runtime class dictionary)
- gui.offers.OffersBannerController - **DECLARES_METHOD** -> gui.offers.OffersBannerController._onConnected (Runtime class dictionary)
- gui.offers.OffersBannerController - **DECLARES_METHOD** -> gui.offers.OffersBannerController._OffersBannerController__hasNotSeenOffers (Runtime class dictionary)
- gui.offers - **IMPORTS** -> gui.offers.offers_banner_controller (Runtime module namespace reference)
- gui.offers.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.IOffersDataProvider.stop (Runtime class dictionary)
- gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.IOffersDataProvider.update (Runtime class dictionary)
- gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.IOffersDataProvider.fini (Runtime class dictionary)
- gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.IOffersDataProvider.init (Runtime class dictionary)
- gui.offers.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.offers.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.IOffersDataProvider.start (Runtime class dictionary)
- gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.offers - **IMPORTS** -> gui.offers.data_provider (Runtime module namespace reference)
- gui.offers.OffersNovelty - **INHERITS** -> skeletons.gui.offers.IOffersNovelty (Runtime class __bases__)
- gui.offers.OffersNovelty - **DECLARES_METHOD** -> gui.offers.OffersNovelty.setAsSeen (Runtime class dictionary)
- gui.offers.OffersNovelty - **DECLARES_METHOD** -> gui.offers.OffersNovelty._OffersNovelty__updateNewOffers (Runtime class dictionary)
- gui.offers.OffersNovelty - **DECLARES_METHOD** -> gui.offers.OffersNovelty._OffersNovelty__updateNovelty (Runtime class dictionary)
- gui.offers.OffersNovelty - **DECLARES_METHOD** -> gui.offers.OffersNovelty.fini (Runtime class dictionary)
- gui.offers.OffersNovelty - **DECLARES_METHOD** -> gui.offers.OffersNovelty._OffersNovelty__getViewedOffers (Runtime class dictionary)
- gui.offers.OffersNovelty - **DECLARES_PROPERTY** -> gui.offers.OffersNovelty._serverSettings (Runtime property descriptor)
- gui.offers.OffersNovelty - **DECLARES_METHOD** -> gui.offers.OffersNovelty._OffersNovelty__setViewedOffers (Runtime class dictionary)
- gui.offers.OffersNovelty - **DECLARES_METHOD** -> gui.offers.OffersNovelty.saveAsSeen (Runtime class dictionary)
- gui.offers.OffersNovelty - **DECLARES_PROPERTY** -> gui.offers.OffersNovelty.showNovelty (Runtime property descriptor)
- gui.offers.OffersNovelty - **DECLARES_METHOD** -> gui.offers.OffersNovelty.init (Runtime class dictionary)
- gui.offers.OffersNovelty - **DECLARES_PROPERTY** -> gui.offers.OffersNovelty.noveltyCount (Runtime property descriptor)
- gui.offers.OffersNovelty - **DECLARES_METHOD** -> gui.offers.OffersNovelty._onServerSettingsChanged (Runtime class dictionary)
- gui.offers.OffersNovelty - **DECLARES_METHOD** -> gui.offers.OffersNovelty._onConnected (Runtime class dictionary)
- gui.offers.OffersNovelty - **DECLARES_METHOD** -> gui.offers.OffersNovelty._OffersNovelty__clearNotActiveOffers (Runtime class dictionary)