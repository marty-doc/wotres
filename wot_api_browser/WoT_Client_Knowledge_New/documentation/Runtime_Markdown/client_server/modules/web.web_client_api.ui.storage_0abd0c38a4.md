# web.web_client_api.ui.storage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.ui.storage
- **Objects:** 37
- **Updated:** 2026-12-02 11:23:48

## Objects

### web.web_client_api.ui.storage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/ui/storage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "Field", 
    "IOffersDataProvider", 
    "STORAGE_CONSTANTS", 
    "StorageWebApiMixin", 
    "W2CSchema", 
    "WebCommandException", 
    "_OpenOfferSchema", 
    "_OpenStorageSchema", 
    "_validateSection", 
    "absolute_import", 
    "basestring", 
    "dependency", 
    "getSectionsList", 
    "shared_events", 
    "w2c"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.storage.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.storage.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.storage.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.storage.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.storage.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.storage.IOffersDataProvider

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

### web.web_client_api.ui.storage.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.storage.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.storage.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.storage.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.storage.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.storage.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.storage.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.storage.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.storage.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.storage.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration, Store and Purchases

### web.web_client_api.ui.storage.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.storage.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.storage.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.storage.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.storage.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.storage.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.storage.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.storage.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.storage.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.storage.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.storage.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.storage.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.storage.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.storage.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.storage.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.storage.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.storage.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.storage.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.storage.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.storage.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.storage.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.storage.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.storage.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.storage.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.storage.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.storage.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.storage.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.storage.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.storage.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.storage.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.storage.STORAGE_CONSTANTS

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

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.storage.StorageWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_offersProvider", 
    "openOffer", 
    "openStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.storage.StorageWebApiMixin.openOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.storage.StorageWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.storage.StorageWebApiMixin.openStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.storage.StorageWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.storage.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.storage.WebCommandException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.ui.storage._OpenOfferSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "offer_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.storage._OpenStorageSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "section_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.storage._validateSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Security and Validation, XML and Game Configuration

### web.web_client_api.ui.storage.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.ui.storage.getSectionsList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.ui.storage.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- web.web_client_api.ui.storage.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.storage.WebCommandException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- web.web_client_api.ui.storage.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.storage.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.storage.Field - **DECLARES_METHOD** -> web.web_client_api.ui.storage.Field.hasType (Runtime class dictionary)
- web.web_client_api.ui.storage.Field - **DECLARES_METHOD** -> web.web_client_api.ui.storage.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ui.storage._OpenOfferSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.storage - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- web.web_client_api.ui.storage.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.storage.IOffersDataProvider - **DECLARES_METHOD** -> web.web_client_api.ui.storage.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- web.web_client_api.ui.storage.IOffersDataProvider - **DECLARES_METHOD** -> web.web_client_api.ui.storage.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- web.web_client_api.ui.storage.IOffersDataProvider - **DECLARES_METHOD** -> web.web_client_api.ui.storage.IOffersDataProvider.stop (Runtime class dictionary)
- web.web_client_api.ui.storage.IOffersDataProvider - **DECLARES_METHOD** -> web.web_client_api.ui.storage.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- web.web_client_api.ui.storage.IOffersDataProvider - **DECLARES_METHOD** -> web.web_client_api.ui.storage.IOffersDataProvider.update (Runtime class dictionary)
- web.web_client_api.ui.storage.IOffersDataProvider - **DECLARES_METHOD** -> web.web_client_api.ui.storage.IOffersDataProvider.fini (Runtime class dictionary)
- web.web_client_api.ui.storage.IOffersDataProvider - **DECLARES_METHOD** -> web.web_client_api.ui.storage.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- web.web_client_api.ui.storage.IOffersDataProvider - **DECLARES_METHOD** -> web.web_client_api.ui.storage.IOffersDataProvider.getOffer (Runtime class dictionary)
- web.web_client_api.ui.storage.IOffersDataProvider - **DECLARES_METHOD** -> web.web_client_api.ui.storage.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- web.web_client_api.ui.storage.IOffersDataProvider - **DECLARES_METHOD** -> web.web_client_api.ui.storage.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- web.web_client_api.ui.storage.IOffersDataProvider - **DECLARES_METHOD** -> web.web_client_api.ui.storage.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- web.web_client_api.ui.storage.IOffersDataProvider - **DECLARES_METHOD** -> web.web_client_api.ui.storage.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- web.web_client_api.ui.storage.IOffersDataProvider - **DECLARES_METHOD** -> web.web_client_api.ui.storage.IOffersDataProvider.init (Runtime class dictionary)
- web.web_client_api.ui.storage.IOffersDataProvider - **DECLARES_PROPERTY** -> web.web_client_api.ui.storage.IOffersDataProvider.isSynced (Runtime property descriptor)
- web.web_client_api.ui.storage.IOffersDataProvider - **DECLARES_METHOD** -> web.web_client_api.ui.storage.IOffersDataProvider.start (Runtime class dictionary)
- web.web_client_api.ui.storage.IOffersDataProvider - **DECLARES_METHOD** -> web.web_client_api.ui.storage.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- web.web_client_api.ui.storage.IOffersDataProvider - **DECLARES_METHOD** -> web.web_client_api.ui.storage.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- web.web_client_api.ui.storage.IOffersDataProvider - **DECLARES_METHOD** -> web.web_client_api.ui.storage.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- web.web_client_api.ui.storage.IOffersDataProvider - **DECLARES_METHOD** -> web.web_client_api.ui.storage.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- web.web_client_api.ui.storage.IOffersDataProvider - **DECLARES_METHOD** -> web.web_client_api.ui.storage.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- web.web_client_api.ui.storage - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.ui.storage._OpenStorageSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.storage.StorageWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.storage.StorageWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.storage.StorageWebApiMixin.openOffer (Runtime class dictionary)
- web.web_client_api.ui.storage.StorageWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.storage.StorageWebApiMixin.openStorage (Runtime class dictionary)
- web.web_client_api.ui.storage.STORAGE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)