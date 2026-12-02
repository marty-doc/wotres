# gui.platform.catalog_service

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.platform.catalog_service
- **Objects:** 17
- **Updated:** 2026-12-02 11:14:54

## Objects

### gui.platform.catalog_service

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/catalog_service/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "IPurchaseCache", 
    "PurchaseCache", 
    "controller", 
    "getPurchaseCache"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.catalog_service.IPurchaseCache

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

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.platform.catalog_service.IPurchaseCache.canBeRequestedFromProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.IPurchaseCache"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, User Interface, Missions and Objectives

### gui.platform.catalog_service.IPurchaseCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.IPurchaseCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.platform.catalog_service.IPurchaseCache.getCachedPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.IPurchaseCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.platform.catalog_service.IPurchaseCache.getProductCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.IPurchaseCache"
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration

### gui.platform.catalog_service.IPurchaseCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.IPurchaseCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.platform.catalog_service.IPurchaseCache.requestPurchaseByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.IPurchaseCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.catalog_service.PurchaseCache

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

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.platform.catalog_service.PurchaseCache._PurchaseCache__constructFullUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, productCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.PurchaseCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.platform.catalog_service.PurchaseCache.canBeRequestedFromProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.PurchaseCache"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, User Interface, Missions and Objectives

### gui.platform.catalog_service.PurchaseCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.PurchaseCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.platform.catalog_service.PurchaseCache.getCachedPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, productCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.PurchaseCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.platform.catalog_service.PurchaseCache.getProductCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, metaData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.PurchaseCache"
}

**Additional Topics:** Store and Purchases, User Interface, Platform and System Integration

### gui.platform.catalog_service.PurchaseCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.PurchaseCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.platform.catalog_service.PurchaseCache.requestPurchaseByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.catalog_service.PurchaseCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.catalog_service.getPurchaseCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

## Relationships

- gui.platform.catalog_service - **IMPORTS** -> gui.platform.catalog_service.controller (Runtime module namespace reference)
- gui.platform.catalog_service.IPurchaseCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.catalog_service.IPurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.IPurchaseCache.fini (Runtime class dictionary)
- gui.platform.catalog_service.IPurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.IPurchaseCache.getProductCode (Runtime class dictionary)
- gui.platform.catalog_service.IPurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.IPurchaseCache.init (Runtime class dictionary)
- gui.platform.catalog_service.IPurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.IPurchaseCache.canBeRequestedFromProduct (Runtime class dictionary)
- gui.platform.catalog_service.IPurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.IPurchaseCache.getCachedPurchase (Runtime class dictionary)
- gui.platform.catalog_service.IPurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.IPurchaseCache.requestPurchaseByID (Runtime class dictionary)
- gui.platform.catalog_service.PurchaseCache - **INHERITS** -> skeletons.gui.platform.catalog_service_controller.IPurchaseCache (Runtime class __bases__)
- gui.platform.catalog_service.PurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.PurchaseCache.getProductCode (Runtime class dictionary)
- gui.platform.catalog_service.PurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.PurchaseCache.canBeRequestedFromProduct (Runtime class dictionary)
- gui.platform.catalog_service.PurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.PurchaseCache.requestPurchaseByID (Runtime class dictionary)
- gui.platform.catalog_service.PurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.PurchaseCache.fini (Runtime class dictionary)
- gui.platform.catalog_service.PurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.PurchaseCache.init (Runtime class dictionary)
- gui.platform.catalog_service.PurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.PurchaseCache.getCachedPurchase (Runtime class dictionary)
- gui.platform.catalog_service.PurchaseCache - **DECLARES_METHOD** -> gui.platform.catalog_service.PurchaseCache._PurchaseCache__constructFullUrl (Runtime class dictionary)