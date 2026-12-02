# account_helpers.offers.events_data

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.offers.events_data
- **Objects:** 127
- **Updated:** 2026-12-02 10:57:15

## Objects

### account_helpers.offers.events_data

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/offers/events_data.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CDN_KEY", 
    "Currency", 
    "DEFAULT_PRIORITY", 
    "IItemsCache", 
    "IOffersDataProvider", 
    "OFFER_BONUSES_PRIORITY", 
    "OfferEventData", 
    "OfferGift", 
    "PREMIUM_ENTITLEMENTS", 
    "R", 
    "RentType", 
    "VehiclesBonus", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getClientLanguage", 
    "getGfImagePath", 
    "getOfferBonuses", 
    "logging", 
    "time", 
    "time_utils", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.CDN_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

cdn

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.Currency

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

**Additional Topics:** Events and Handlers, Progression and Economy, Store and Purchases

### account_helpers.offers.events_data.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.Currency"
}

**Additional Topics:** Events and Handlers, Localization and Text, Progression and Economy, Store and Purchases

### account_helpers.offers.events_data.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.Currency"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Store and Purchases

### account_helpers.offers.events_data.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.Currency"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Store and Purchases

### account_helpers.offers.events_data.DEFAULT_PRIORITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

17

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IItemsCache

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

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.IItemsCache"
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.IItemsCache"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.IItemsCache"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.IItemsCache"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.IItemsCache"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.IItemsCache"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IOffersDataProvider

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

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider"
}

**Additional Topics:** Events and Handlers, File System and Packages, Resources and Configuration, Store and Purchases

### account_helpers.offers.events_data.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.IOffersDataProvider"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData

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

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData._receivedGifts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData._tokensCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.availableGifts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.availableGiftsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.availableTokens

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.cdnBannerLogoPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, File System and Packages, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.cdnGiftsBackgroundPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, File System and Packages, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.cdnGiftsTokenImgPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, File System and Packages, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.cdnLocFilePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, File System and Packages, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.cdnLogoPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, File System and Packages, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.cdnSignBigImgPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, File System and Packages, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.cdnSignSmallImgPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, File System and Packages, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.clicksCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.expiration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.getAllGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.getFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.getFinishTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.getFirstGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.getGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, giftID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.getGiftAvailableCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, giftID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.giftToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.giftTokenCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.isOfferAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.isOfferUnlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.isOutOfDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.isOutOfLimit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.priority

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.showBanner

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.showInGUI

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.showPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.showWhenZeroCurrency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Store and Purchases

### account_helpers.offers.events_data.OfferEventData.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferEventData"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferGift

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

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferGift.bonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferGift.bonusType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferGift.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferGift.buttonLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferGift.cdnIconPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, File System and Packages, Store and Purchases

### account_helpers.offers.events_data.OfferGift.cdnImagePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, File System and Packages, Store and Purchases

### account_helpers.offers.events_data.OfferGift.cdnLocFilePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, File System and Packages, Store and Purchases

### account_helpers.offers.events_data.OfferGift.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferGift.fromCdn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferGift.giftCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferGift.highlight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferGift.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferGift.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferGift.inventoryCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferGift.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferGift.isVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.OfferGift.isWithSlotBonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferGift.limit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferGift.nationFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferGift.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferGift.rawBonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferGift.rentType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferGift.rentValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.OfferGift.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.offers.events_data.OfferGift"
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.PREMIUM_ENTITLEMENTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL_TYPES", 
    "BASIC", 
    "PLUS", 
    "VIP"
  ], 
  "bases": []
}

**Additional Topics:** Store and Purchases, Events and Handlers

### account_helpers.offers.events_data.R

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

**Additional Topics:** XML and Game Configuration, Events and Handlers, Resources and Configuration, Store and Purchases

### account_helpers.offers.events_data.RentType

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

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.VehiclesBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "VEHICLES_BONUS", 
    "_VehiclesBonus__getCommonAwardsVOs", 
    "_VehiclesBonus__getVehicleVO", 
    "_getWrappedBonusList", 
    "checkIsCompensatedVehicle", 
    "compensation", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getIcon", 
    "getIconLabel", 
    "getRentBattles", 
    "getRentCycle", 
    "getRentDays", 
    "getRentInfo", 
    "getRentSeason", 
    "getRentWins", 
    "getTmanRoleLevel", 
    "getTooltipIcon", 
    "getVehicles", 
    "getVehiclesCrewBonuses", 
    "isNonZeroCompensation", 
    "isRentVehicle", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.VehiclesBonus._VehiclesBonus__getVehicleVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, vehicleInfo, iconGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.VehiclesBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.VehiclesBonus.checkIsCompensatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.VehiclesBonus.compensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.VehiclesBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.VehiclesBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.VehiclesBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.VehiclesBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.VehiclesBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.VehiclesBonus.getRentBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.VehiclesBonus.getRentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.VehiclesBonus.getRentDays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.VehiclesBonus.getRentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.VehiclesBonus.getRentSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.VehiclesBonus.getRentWins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.VehiclesBonus.getTmanRoleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.VehiclesBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.VehiclesBonus.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.VehiclesBonus.getVehiclesCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus"
}

**Additional Topics:** Crew and Skills, Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.VehiclesBonus.isNonZeroCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.VehiclesBonus.isRentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data.VehiclesBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.offers.events_data.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, Store and Purchases, Vehicles

### account_helpers.offers.events_data._logger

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

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Store and Purchases

### account_helpers.offers.events_data.getClientLanguage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Localization and Text, Store and Purchases

### account_helpers.offers.events_data.getGfImagePath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (imgPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, File System and Packages, Store and Purchases

### account_helpers.offers.events_data.getOfferBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Store and Purchases

### account_helpers.offers.events_data.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

## Relationships

- account_helpers.offers.events_data - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.offers.events_data - **IMPORTS** -> time (Runtime module namespace reference)
- account_helpers.offers.events_data - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- account_helpers.offers.events_data.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.offers.events_data.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.events_data.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.events_data.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.events_data.IOffersDataProvider.stop (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.events_data.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.events_data.IOffersDataProvider.update (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.events_data.IOffersDataProvider.fini (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.events_data.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.events_data.IOffersDataProvider.getOffer (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.events_data.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.events_data.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.events_data.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.events_data.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.events_data.IOffersDataProvider.init (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.IOffersDataProvider.isSynced (Runtime property descriptor)
- account_helpers.offers.events_data.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.events_data.IOffersDataProvider.start (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.events_data.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.events_data.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.events_data.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.events_data.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- account_helpers.offers.events_data.IOffersDataProvider - **DECLARES_METHOD** -> account_helpers.offers.events_data.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- account_helpers.offers.events_data.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.events_data.VehiclesBonus.formattedList (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.events_data.VehiclesBonus.formatValue (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.events_data.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.events_data.VehiclesBonus.getIconLabel (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.events_data.VehiclesBonus.getRentCycle (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.events_data.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.events_data.VehiclesBonus.getRentWins (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.events_data.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.events_data.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.events_data.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.events_data.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.events_data.VehiclesBonus.getRentSeason (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.events_data.VehiclesBonus.getIcon (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.events_data.VehiclesBonus.format (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.events_data.VehiclesBonus.getVehicles (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.events_data.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.events_data.VehiclesBonus.compensation (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.events_data.VehiclesBonus.getRentDays (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.events_data.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.events_data.VehiclesBonus.getRentBattles (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.events_data.VehiclesBonus.getRentInfo (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.events_data.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- account_helpers.offers.events_data.VehiclesBonus - **DECLARES_METHOD** -> account_helpers.offers.events_data.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- account_helpers.offers.events_data.OfferEventData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.isOutOfDate (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.showWhenZeroCurrency (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.giftToken (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_METHOD** -> account_helpers.offers.events_data.OfferEventData.getGift (Runtime class dictionary)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_METHOD** -> account_helpers.offers.events_data.OfferEventData.getFirstGift (Runtime class dictionary)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.id (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.availableGiftsCount (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.clicksCount (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.cdnSignBigImgPath (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.cdnGiftsTokenImgPath (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.priority (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_METHOD** -> account_helpers.offers.events_data.OfferEventData.getAllGifts (Runtime class dictionary)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_METHOD** -> account_helpers.offers.events_data.OfferEventData.getGiftAvailableCount (Runtime class dictionary)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.isOfferUnlocked (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.cdnLocFilePath (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData._tokensCache (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData._receivedGifts (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.cdnLogoPath (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.showPrice (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.availableGifts (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.showBanner (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_METHOD** -> account_helpers.offers.events_data.OfferEventData.getFinishTimeLeft (Runtime class dictionary)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.showInGUI (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.cdnBannerLogoPath (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.availableTokens (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.isOfferAvailable (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.isOutOfLimit (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_METHOD** -> account_helpers.offers.events_data.OfferEventData.getFinishTime (Runtime class dictionary)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.cdnGiftsBackgroundPath (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.giftTokenCount (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.cdnSignSmallImgPath (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.expiration (Runtime property descriptor)
- account_helpers.offers.events_data.OfferEventData - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferEventData.token (Runtime property descriptor)
- account_helpers.offers.events_data.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- account_helpers.offers.events_data.IItemsCache - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.IItemsCache.waitForSync (Runtime property descriptor)
- account_helpers.offers.events_data.IItemsCache - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.IItemsCache.items (Runtime property descriptor)
- account_helpers.offers.events_data.IItemsCache - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- account_helpers.offers.events_data.IItemsCache - **DECLARES_METHOD** -> account_helpers.offers.events_data.IItemsCache.update (Runtime class dictionary)
- account_helpers.offers.events_data.IItemsCache - **DECLARES_METHOD** -> account_helpers.offers.events_data.IItemsCache.fini (Runtime class dictionary)
- account_helpers.offers.events_data.IItemsCache - **DECLARES_METHOD** -> account_helpers.offers.events_data.IItemsCache.init (Runtime class dictionary)
- account_helpers.offers.events_data.IItemsCache - **DECLARES_METHOD** -> account_helpers.offers.events_data.IItemsCache.onDisconnected (Runtime class dictionary)
- account_helpers.offers.events_data - **IMPORTS** -> logging (Runtime module namespace reference)
- account_helpers.offers.events_data.RentType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.offers.events_data.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.offers.events_data.Currency - **DECLARES_METHOD** -> account_helpers.offers.events_data.Currency.currencyExternalName (Runtime class dictionary)
- account_helpers.offers.events_data.Currency - **DECLARES_METHOD** -> account_helpers.offers.events_data.Currency.currencyInternalName (Runtime class dictionary)
- account_helpers.offers.events_data.Currency - **DECLARES_METHOD** -> account_helpers.offers.events_data.Currency.convertExternal (Runtime class dictionary)
- account_helpers.offers.events_data - **IMPORTS** -> typing (Runtime module namespace reference)
- account_helpers.offers.events_data - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- account_helpers.offers.events_data - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- account_helpers.offers.events_data.OfferGift - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.offers.events_data.OfferGift - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferGift.buttonLabel (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferGift.description (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferGift.bonus (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferGift.price (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferGift.fromCdn (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferGift.rentType (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferGift.rentValue (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferGift.isVehicle (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferGift.bonusType (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferGift.id (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferGift.icon (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferGift.title (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferGift.isDisabled (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferGift.giftCount (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferGift.nationFlag (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferGift.cdnImagePath (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferGift.bonuses (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift - **DECLARES_METHOD** -> account_helpers.offers.events_data.OfferGift.limit (Runtime class dictionary)
- account_helpers.offers.events_data.OfferGift - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferGift.inventoryCount (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferGift.cdnIconPath (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferGift.highlight (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferGift.rawBonuses (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferGift.isWithSlotBonus (Runtime property descriptor)
- account_helpers.offers.events_data.OfferGift - **DECLARES_PROPERTY** -> account_helpers.offers.events_data.OfferGift.cdnLocFilePath (Runtime property descriptor)