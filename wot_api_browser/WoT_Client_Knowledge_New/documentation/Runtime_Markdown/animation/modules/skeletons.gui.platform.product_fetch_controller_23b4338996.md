# skeletons.gui.platform.product_fetch_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.gui.platform.product_fetch_controller
- **Objects:** 11
- **Updated:** 2026-12-02 11:22:47

## Objects

### skeletons.gui.platform.product_fetch_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/gui/platform/product_fetch_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "IPlatformRequestController", 
    "IProductFetchController", 
    "ISubscriptionProductsFetchController", 
    "IUserSubscriptionsFetchController", 
    "IWotShopFetchController", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.platform.product_fetch_controller.IPlatformRequestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.product_fetch_controller.IPlatformRequestController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.product_fetch_controller.IPlatformRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.product_fetch_controller.IPlatformRequestController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.product_fetch_controller.IPlatformRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.product_fetch_controller.IProductFetchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getProducts", 
    "reset"
  ], 
  "bases": [
    "skeletons.gui.platform.controller.IPlatformRequestController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.platform.product_fetch_controller.IProductFetchController.getProducts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.product_fetch_controller.IProductFetchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.platform.product_fetch_controller.IProductFetchController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.product_fetch_controller.IProductFetchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.platform.product_fetch_controller.ISubscriptionProductsFetchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.platform.product_fetch_controller.IProductFetchController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.platform.product_fetch_controller.IUserSubscriptionsFetchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.platform.controller.IPlatformRequestController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### skeletons.gui.platform.product_fetch_controller.IWotShopFetchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getProducts"
  ], 
  "bases": [
    "skeletons.gui.platform.product_fetch_controller.IProductFetchController"
  ]
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables, User Interface

### skeletons.gui.platform.product_fetch_controller.IWotShopFetchController.getProducts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.platform.product_fetch_controller.IWotShopFetchController"
}

**Additional Topics:** Store and Purchases, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- skeletons.gui.platform.product_fetch_controller.IWotShopFetchController - **INHERITS** -> skeletons.gui.platform.product_fetch_controller.IProductFetchController (Runtime class __bases__)
- skeletons.gui.platform.product_fetch_controller.IWotShopFetchController - **DECLARES_METHOD** -> skeletons.gui.platform.product_fetch_controller.IWotShopFetchController.getProducts (Runtime class dictionary)
- skeletons.gui.platform.product_fetch_controller.IProductFetchController - **INHERITS** -> skeletons.gui.platform.controller.IPlatformRequestController (Runtime class __bases__)
- skeletons.gui.platform.product_fetch_controller.IProductFetchController - **DECLARES_METHOD** -> skeletons.gui.platform.product_fetch_controller.IProductFetchController.reset (Runtime class dictionary)
- skeletons.gui.platform.product_fetch_controller.IProductFetchController - **DECLARES_METHOD** -> skeletons.gui.platform.product_fetch_controller.IProductFetchController.getProducts (Runtime class dictionary)
- skeletons.gui.platform.product_fetch_controller.IUserSubscriptionsFetchController - **INHERITS** -> skeletons.gui.platform.controller.IPlatformRequestController (Runtime class __bases__)
- skeletons.gui.platform.product_fetch_controller.ISubscriptionProductsFetchController - **INHERITS** -> skeletons.gui.platform.product_fetch_controller.IProductFetchController (Runtime class __bases__)
- skeletons.gui.platform.product_fetch_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- skeletons.gui.platform.product_fetch_controller.IPlatformRequestController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.platform.product_fetch_controller.IPlatformRequestController - **DECLARES_METHOD** -> skeletons.gui.platform.product_fetch_controller.IPlatformRequestController.fini (Runtime class dictionary)
- skeletons.gui.platform.product_fetch_controller.IPlatformRequestController - **DECLARES_METHOD** -> skeletons.gui.platform.product_fetch_controller.IPlatformRequestController.init (Runtime class dictionary)