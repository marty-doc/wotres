# gui.shared.utils.requesters.offers_requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.utils.requesters.offers_requester
- **Objects:** 14
- **Updated:** 2026-12-02 11:17:31

## Objects

### gui.shared.utils.requesters.offers_requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/offers_requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "IOffersRequester", 
    "OffersRequester", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester.getCacheValueByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.shared.utils.requesters.offers_requester.IOffersRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getReceivedGifts", 
    "isBannerSeen"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.offers_requester.IOffersRequester.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.offers_requester.IOffersRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.offers_requester.IOffersRequester.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.offers_requester.IOffersRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.offers_requester.OffersRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_OffersRequester__getOffer", 
    "_requestCache", 
    "getReceivedGifts", 
    "isBannerSeen"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IOffersRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.offers_requester.OffersRequester._OffersRequester__getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.offers_requester.OffersRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.offers_requester.OffersRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.offers_requester.OffersRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.offers_requester.OffersRequester.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.offers_requester.OffersRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.shared.utils.requesters.offers_requester.OffersRequester.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.offers_requester.OffersRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

## Relationships

- gui.shared.utils.requesters.offers_requester.OffersRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.offers_requester.OffersRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IOffersRequester (Runtime class __bases__)
- gui.shared.utils.requesters.offers_requester.OffersRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.offers_requester.OffersRequester.getReceivedGifts (Runtime class dictionary)
- gui.shared.utils.requesters.offers_requester.OffersRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.offers_requester.OffersRequester.isBannerSeen (Runtime class dictionary)
- gui.shared.utils.requesters.offers_requester.OffersRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.offers_requester.OffersRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.offers_requester.OffersRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.offers_requester.OffersRequester._OffersRequester__getOffer (Runtime class dictionary)
- gui.shared.utils.requesters.offers_requester.IOffersRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.offers_requester.IOffersRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.offers_requester.IOffersRequester.getReceivedGifts (Runtime class dictionary)
- gui.shared.utils.requesters.offers_requester.IOffersRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.offers_requester.IOffersRequester.isBannerSeen (Runtime class dictionary)
- gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.offers_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.offers_requester - **IMPORTS** -> BigWorld (Runtime module namespace reference)