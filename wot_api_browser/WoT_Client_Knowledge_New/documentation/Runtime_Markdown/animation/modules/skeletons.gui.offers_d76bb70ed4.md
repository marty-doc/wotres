# skeletons.gui.offers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.gui.offers
- **Objects:** 36
- **Updated:** 2026-12-02 11:22:47

## Objects

### skeletons.gui.offers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/gui/offers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "INovelty", 
    "IOffersBannerController", 
    "IOffersDataProvider", 
    "IOffersNovelty", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.INovelty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "fini", 
    "init", 
    "noveltyCount", 
    "onUpdated", 
    "setAsSeen", 
    "showNovelty"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.INovelty.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.INovelty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.INovelty.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.INovelty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.INovelty.noveltyCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.offers.INovelty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.INovelty.setAsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.INovelty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.INovelty.showNovelty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.offers.INovelty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersBannerController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersBannerController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersBannerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersBannerController.hideBanners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersBannerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersBannerController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersBannerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersBannerController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersBannerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersBannerController.showBanners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersBannerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersDataProvider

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

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### skeletons.gui.offers.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersNovelty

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

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### skeletons.gui.offers.IOffersNovelty.saveAsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.offers.IOffersNovelty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

## Relationships

- skeletons.gui.offers.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersDataProvider.stop (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersDataProvider.update (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersDataProvider.fini (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersDataProvider.getOffer (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersDataProvider.init (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider - **DECLARES_PROPERTY** -> skeletons.gui.offers.IOffersDataProvider.isSynced (Runtime property descriptor)
- skeletons.gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersDataProvider.start (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- skeletons.gui.offers.IOffersDataProvider - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- skeletons.gui.offers.IOffersNovelty - **INHERITS** -> skeletons.gui.INovelty (Runtime class __bases__)
- skeletons.gui.offers.IOffersNovelty - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersNovelty.saveAsSeen (Runtime class dictionary)
- skeletons.gui.offers.IOffersBannerController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.offers.IOffersBannerController - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersBannerController.fini (Runtime class dictionary)
- skeletons.gui.offers.IOffersBannerController - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersBannerController.showBanners (Runtime class dictionary)
- skeletons.gui.offers.IOffersBannerController - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersBannerController.isEnabled (Runtime class dictionary)
- skeletons.gui.offers.IOffersBannerController - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersBannerController.init (Runtime class dictionary)
- skeletons.gui.offers.IOffersBannerController - **DECLARES_METHOD** -> skeletons.gui.offers.IOffersBannerController.hideBanners (Runtime class dictionary)
- skeletons.gui.offers - **IMPORTS** -> typing (Runtime module namespace reference)
- skeletons.gui.offers.INovelty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.offers.INovelty - **DECLARES_METHOD** -> skeletons.gui.offers.INovelty.fini (Runtime class dictionary)
- skeletons.gui.offers.INovelty - **DECLARES_METHOD** -> skeletons.gui.offers.INovelty.setAsSeen (Runtime class dictionary)
- skeletons.gui.offers.INovelty - **DECLARES_PROPERTY** -> skeletons.gui.offers.INovelty.noveltyCount (Runtime property descriptor)
- skeletons.gui.offers.INovelty - **DECLARES_METHOD** -> skeletons.gui.offers.INovelty.init (Runtime class dictionary)
- skeletons.gui.offers.INovelty - **DECLARES_PROPERTY** -> skeletons.gui.offers.INovelty.showNovelty (Runtime property descriptor)