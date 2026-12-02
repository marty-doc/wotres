# skeletons.gui.platform.catalog_service_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.gui.platform.catalog_service_controller
- **Objects:** 8
- **Updated:** 2026-12-02 11:22:47

## Objects

### skeletons.gui.platform.catalog_service_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/gui/platform/catalog_service_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IPurchaseCache", 
    "absolute_import", 
    "adisp"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.platform.catalog_service_controller.IPurchaseCache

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.platform.catalog_service_controller.IPurchaseCache.canBeRequestedFromProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.catalog_service_controller.IPurchaseCache"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Entities and Components, Equipment and Consumables

### skeletons.gui.platform.catalog_service_controller.IPurchaseCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.catalog_service_controller.IPurchaseCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.platform.catalog_service_controller.IPurchaseCache.getCachedPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.catalog_service_controller.IPurchaseCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.platform.catalog_service_controller.IPurchaseCache.getProductCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.catalog_service_controller.IPurchaseCache"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.catalog_service_controller.IPurchaseCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.catalog_service_controller.IPurchaseCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.platform.catalog_service_controller.IPurchaseCache.requestPurchaseByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.catalog_service_controller.IPurchaseCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- skeletons.gui.platform.catalog_service_controller - **IMPORTS** -> adisp (Runtime module namespace reference)
- skeletons.gui.platform.catalog_service_controller.IPurchaseCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.platform.catalog_service_controller.IPurchaseCache - **DECLARES_METHOD** -> skeletons.gui.platform.catalog_service_controller.IPurchaseCache.fini (Runtime class dictionary)
- skeletons.gui.platform.catalog_service_controller.IPurchaseCache - **DECLARES_METHOD** -> skeletons.gui.platform.catalog_service_controller.IPurchaseCache.getProductCode (Runtime class dictionary)
- skeletons.gui.platform.catalog_service_controller.IPurchaseCache - **DECLARES_METHOD** -> skeletons.gui.platform.catalog_service_controller.IPurchaseCache.init (Runtime class dictionary)
- skeletons.gui.platform.catalog_service_controller.IPurchaseCache - **DECLARES_METHOD** -> skeletons.gui.platform.catalog_service_controller.IPurchaseCache.canBeRequestedFromProduct (Runtime class dictionary)
- skeletons.gui.platform.catalog_service_controller.IPurchaseCache - **DECLARES_METHOD** -> skeletons.gui.platform.catalog_service_controller.IPurchaseCache.getCachedPurchase (Runtime class dictionary)
- skeletons.gui.platform.catalog_service_controller.IPurchaseCache - **DECLARES_METHOD** -> skeletons.gui.platform.catalog_service_controller.IPurchaseCache.requestPurchaseByID (Runtime class dictionary)