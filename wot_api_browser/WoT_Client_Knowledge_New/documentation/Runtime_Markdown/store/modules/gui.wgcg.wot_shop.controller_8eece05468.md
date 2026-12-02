# gui.wgcg.wot_shop.controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Store and Purchases
- **Identifier:** REPL://module/gui.wgcg.wot_shop.controller
- **Objects:** 18
- **Updated:** 2026-12-02 11:18:02

## Objects

### gui.wgcg.wot_shop.controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgcg/wot_shop/controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AsyncReturn", 
    "IShopController", 
    "IWotShopController", 
    "IWotShopFetchController", 
    "IWotShopPurchaseController", 
    "WotShopController", 
    "_logger", 
    "dependency", 
    "logging", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.wgcg.wot_shop.controller.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.wgcg.wot_shop.controller.IShopController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "buyProduct", 
    "fetchProducts", 
    "fini"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.wgcg.wot_shop.controller.IShopController.buyProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storefront, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.wot_shop.controller.IShopController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.wgcg.wot_shop.controller.IShopController.fetchProducts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.wot_shop.controller.IShopController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.wgcg.wot_shop.controller.IShopController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.wot_shop.controller.IShopController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.wgcg.wot_shop.controller.IWotShopController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.wgcg.wot_shop.controller.IShopController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.wgcg.wot_shop.controller.IWotShopFetchController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.wgcg.wot_shop.controller.IWotShopFetchController.getProducts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.wot_shop.controller.IWotShopFetchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.wgcg.wot_shop.controller.IWotShopPurchaseController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "purchaseProduct"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.wgcg.wot_shop.controller.IWotShopPurchaseController.purchaseProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storefront, productCode, productPrice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.wot_shop.controller.IWotShopPurchaseController"
}

### gui.wgcg.wot_shop.controller.WotShopController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_WotShopController__wotShopFetchController", 
    "_WotShopController__wotShopPurchaseController", 
    "buyProduct", 
    "fetchProducts", 
    "fini"
  ], 
  "bases": [
    "gui.wgcg.wot_shop.controller.IWotShopController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.wgcg.wot_shop.controller.WotShopController.buyProduct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.wot_shop.controller.WotShopController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.wgcg.wot_shop.controller.WotShopController.fetchProducts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.wot_shop.controller.WotShopController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.wgcg.wot_shop.controller.WotShopController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.wot_shop.controller.WotShopController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.wgcg.wot_shop.controller._logger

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.wgcg.wot_shop.controller.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.wgcg.wot_shop.controller.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.wgcg.wot_shop.controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.wgcg.wot_shop.controller.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.wgcg.wot_shop.controller.IShopController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.wot_shop.controller.IShopController - **DECLARES_METHOD** -> gui.wgcg.wot_shop.controller.IShopController.fini (Runtime class dictionary)
- gui.wgcg.wot_shop.controller.IShopController - **DECLARES_METHOD** -> gui.wgcg.wot_shop.controller.IShopController.fetchProducts (Runtime class dictionary)
- gui.wgcg.wot_shop.controller.IShopController - **DECLARES_METHOD** -> gui.wgcg.wot_shop.controller.IShopController.buyProduct (Runtime class dictionary)
- gui.wgcg.wot_shop.controller.IWotShopController - **INHERITS** -> gui.wgcg.wot_shop.controller.IShopController (Runtime class __bases__)
- gui.wgcg.wot_shop.controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.wgcg.wot_shop.controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.wgcg.wot_shop.controller.IWotShopPurchaseController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.wot_shop.controller.IWotShopPurchaseController - **DECLARES_METHOD** -> gui.wgcg.wot_shop.controller.IWotShopPurchaseController.purchaseProduct (Runtime class dictionary)
- gui.wgcg.wot_shop.controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.wgcg.wot_shop.controller.WotShopController - **INHERITS** -> gui.wgcg.wot_shop.controller.IWotShopController (Runtime class __bases__)
- gui.wgcg.wot_shop.controller.WotShopController - **DECLARES_METHOD** -> gui.wgcg.wot_shop.controller.WotShopController.fini (Runtime class dictionary)
- gui.wgcg.wot_shop.controller.WotShopController - **DECLARES_METHOD** -> gui.wgcg.wot_shop.controller.WotShopController.fetchProducts (Runtime class dictionary)
- gui.wgcg.wot_shop.controller.WotShopController - **DECLARES_METHOD** -> gui.wgcg.wot_shop.controller.WotShopController.buyProduct (Runtime class dictionary)
- gui.wgcg.wot_shop.controller.IWotShopFetchController - **INHERITS** -> skeletons.gui.platform.product_fetch_controller.IProductFetchController (Runtime class __bases__)
- gui.wgcg.wot_shop.controller.IWotShopFetchController - **DECLARES_METHOD** -> gui.wgcg.wot_shop.controller.IWotShopFetchController.getProducts (Runtime class dictionary)