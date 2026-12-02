# gui.platform.products_fetcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.platform.products_fetcher
- **Objects:** 28
- **Updated:** 2026-12-02 11:14:55

## Objects

### gui.platform.products_fetcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/products_fetcher/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ISubscriptionProductsFetchController", 
    "IUserSubscriptionsFetchController", 
    "IWotShopFetchController", 
    "SubscriptionProductsFetchController", 
    "UserSubscriptionsFetchController", 
    "WotShopFetcherController", 
    "controller", 
    "fetch_result", 
    "getProductFetchControllers", 
    "product_descriptor", 
    "subscriptions", 
    "typing", 
    "user_subscriptions", 
    "wot_shop"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.ISubscriptionProductsFetchController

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

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.IUserSubscriptionsFetchController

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

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.IWotShopFetchController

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

**Additional Topics:** Store and Purchases, Entities and Components, User Interface, Platform and System Integration

### gui.platform.products_fetcher.IWotShopFetchController.getProducts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.IWotShopFetchController"
}

**Additional Topics:** Store and Purchases, Entities and Components, User Interface, Platform and System Integration

### gui.platform.products_fetcher.SubscriptionProductsFetchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SubscriptionProductsFetchController__onWotPlusChanged", 
    "_updateDescriptorsMap", 
    "_wotPlusCtrl", 
    "defaultProductDescriptor", 
    "fini", 
    "init", 
    "platformParams", 
    "productIDToDescriptor"
  ], 
  "bases": [
    "gui.platform.products_fetcher.controller.ProductsFetchController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.SubscriptionProductsFetchController._SubscriptionProductsFetchController__onWotPlusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.SubscriptionProductsFetchController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.SubscriptionProductsFetchController._updateDescriptorsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.SubscriptionProductsFetchController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.SubscriptionProductsFetchController.defaultProductDescriptor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.SubscriptionProductsFetchController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Python API and Object Model

### gui.platform.products_fetcher.SubscriptionProductsFetchController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.SubscriptionProductsFetchController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.SubscriptionProductsFetchController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.SubscriptionProductsFetchController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.SubscriptionProductsFetchController.platformParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.SubscriptionProductsFetchController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.UserSubscriptionsFetchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_connectionMgr", 
    "_requestSubscriptions", 
    "_webCtrl", 
    "_wotPlusCtrl", 
    "fini", 
    "getSubscriptions", 
    "init", 
    "platformFetchCtx", 
    "reset"
  ], 
  "bases": [
    "skeletons.gui.platform.product_fetch_controller.IUserSubscriptionsFetchController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.UserSubscriptionsFetchController._requestSubscriptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.UserSubscriptionsFetchController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.platform.products_fetcher.UserSubscriptionsFetchController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.UserSubscriptionsFetchController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.UserSubscriptionsFetchController.getSubscriptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.UserSubscriptionsFetchController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.UserSubscriptionsFetchController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.UserSubscriptionsFetchController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.UserSubscriptionsFetchController.platformFetchCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.UserSubscriptionsFetchController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.UserSubscriptionsFetchController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.UserSubscriptionsFetchController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

### gui.platform.products_fetcher.WotShopFetcherController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_createDescriptors", 
    "_fetchResultType", 
    "accountLimitsDescriptor", 
    "categoriesDescriptor", 
    "dataGetKey", 
    "downloadRequired", 
    "getProducts", 
    "platformFetchCtx", 
    "productDescriptor"
  ], 
  "bases": [
    "gui.platform.products_fetcher.controller.ProductsFetchController", 
    "skeletons.gui.platform.product_fetch_controller.IWotShopFetchController"
  ]
}

**Additional Topics:** Store and Purchases, Entities and Components, User Interface, Platform and System Integration

### gui.platform.products_fetcher.WotShopFetcherController._createDescriptors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.WotShopFetcherController"
}

**Additional Topics:** Store and Purchases, Entities and Components, User Interface, Platform and System Integration

### gui.platform.products_fetcher.WotShopFetcherController._fetchResultType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.WotShopFetcherController"
}

**Additional Topics:** Store and Purchases, Entities and Components, User Interface, Platform and System Integration

### gui.platform.products_fetcher.WotShopFetcherController.accountLimitsDescriptor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.WotShopFetcherController"
}

**Additional Topics:** Store and Purchases, Entities and Components, User Interface, Platform and System Integration

### gui.platform.products_fetcher.WotShopFetcherController.categoriesDescriptor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.WotShopFetcherController"
}

**Additional Topics:** Store and Purchases, Entities and Components, User Interface, Platform and System Integration

### gui.platform.products_fetcher.WotShopFetcherController.getProducts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.WotShopFetcherController"
}

**Additional Topics:** Store and Purchases, Entities and Components, User Interface, Platform and System Integration

### gui.platform.products_fetcher.WotShopFetcherController.platformFetchCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.WotShopFetcherController"
}

**Additional Topics:** Store and Purchases, Entities and Components, User Interface, Platform and System Integration

### gui.platform.products_fetcher.WotShopFetcherController.productDescriptor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.products_fetcher.WotShopFetcherController"
}

**Additional Topics:** Store and Purchases, Entities and Components, User Interface, Platform and System Integration

### gui.platform.products_fetcher.getProductFetchControllers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Store and Purchases

## Relationships

- gui.platform.products_fetcher - **IMPORTS** -> gui.platform.products_fetcher.fetch_result (Runtime module namespace reference)
- gui.platform.products_fetcher.IWotShopFetchController - **INHERITS** -> skeletons.gui.platform.product_fetch_controller.IProductFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.IWotShopFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.IWotShopFetchController.getProducts (Runtime class dictionary)
- gui.platform.products_fetcher - **IMPORTS** -> gui.platform.products_fetcher.subscriptions (Runtime module namespace reference)
- gui.platform.products_fetcher - **IMPORTS** -> gui.platform.products_fetcher.user_subscriptions (Runtime module namespace reference)
- gui.platform.products_fetcher.IUserSubscriptionsFetchController - **INHERITS** -> skeletons.gui.platform.controller.IPlatformRequestController (Runtime class __bases__)
- gui.platform.products_fetcher.SubscriptionProductsFetchController - **INHERITS** -> gui.platform.products_fetcher.controller.ProductsFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.SubscriptionProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.SubscriptionProductsFetchController.fini (Runtime class dictionary)
- gui.platform.products_fetcher.SubscriptionProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.SubscriptionProductsFetchController._updateDescriptorsMap (Runtime class dictionary)
- gui.platform.products_fetcher.SubscriptionProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.SubscriptionProductsFetchController.defaultProductDescriptor (Runtime class dictionary)
- gui.platform.products_fetcher.SubscriptionProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.SubscriptionProductsFetchController._SubscriptionProductsFetchController__onWotPlusChanged (Runtime class dictionary)
- gui.platform.products_fetcher.SubscriptionProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.SubscriptionProductsFetchController.init (Runtime class dictionary)
- gui.platform.products_fetcher.SubscriptionProductsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.SubscriptionProductsFetchController.platformParams (Runtime class dictionary)
- gui.platform.products_fetcher - **IMPORTS** -> gui.platform.products_fetcher.controller (Runtime module namespace reference)
- gui.platform.products_fetcher.WotShopFetcherController - **INHERITS** -> gui.platform.products_fetcher.controller.ProductsFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.WotShopFetcherController - **INHERITS** -> skeletons.gui.platform.product_fetch_controller.IWotShopFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.WotShopFetcherController - **DECLARES_METHOD** -> gui.platform.products_fetcher.WotShopFetcherController._createDescriptors (Runtime class dictionary)
- gui.platform.products_fetcher.WotShopFetcherController - **DECLARES_METHOD** -> gui.platform.products_fetcher.WotShopFetcherController.categoriesDescriptor (Runtime class dictionary)
- gui.platform.products_fetcher.WotShopFetcherController - **DECLARES_METHOD** -> gui.platform.products_fetcher.WotShopFetcherController.productDescriptor (Runtime class dictionary)
- gui.platform.products_fetcher.WotShopFetcherController - **DECLARES_PROPERTY** -> gui.platform.products_fetcher.WotShopFetcherController._fetchResultType (Runtime property descriptor)
- gui.platform.products_fetcher.WotShopFetcherController - **DECLARES_METHOD** -> gui.platform.products_fetcher.WotShopFetcherController.accountLimitsDescriptor (Runtime class dictionary)
- gui.platform.products_fetcher.WotShopFetcherController - **DECLARES_METHOD** -> gui.platform.products_fetcher.WotShopFetcherController.platformFetchCtx (Runtime class dictionary)
- gui.platform.products_fetcher.WotShopFetcherController - **DECLARES_METHOD** -> gui.platform.products_fetcher.WotShopFetcherController.getProducts (Runtime class dictionary)
- gui.platform.products_fetcher.ISubscriptionProductsFetchController - **INHERITS** -> skeletons.gui.platform.product_fetch_controller.IProductFetchController (Runtime class __bases__)
- gui.platform.products_fetcher - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.platform.products_fetcher - **IMPORTS** -> gui.platform.products_fetcher.product_descriptor (Runtime module namespace reference)
- gui.platform.products_fetcher - **IMPORTS** -> gui.platform.products_fetcher.wot_shop (Runtime module namespace reference)
- gui.platform.products_fetcher.UserSubscriptionsFetchController - **INHERITS** -> skeletons.gui.platform.product_fetch_controller.IUserSubscriptionsFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.UserSubscriptionsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.UserSubscriptionsFetchController.reset (Runtime class dictionary)
- gui.platform.products_fetcher.UserSubscriptionsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.UserSubscriptionsFetchController.getSubscriptions (Runtime class dictionary)
- gui.platform.products_fetcher.UserSubscriptionsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.UserSubscriptionsFetchController.fini (Runtime class dictionary)
- gui.platform.products_fetcher.UserSubscriptionsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.UserSubscriptionsFetchController._requestSubscriptions (Runtime class dictionary)
- gui.platform.products_fetcher.UserSubscriptionsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.UserSubscriptionsFetchController.init (Runtime class dictionary)
- gui.platform.products_fetcher.UserSubscriptionsFetchController - **DECLARES_METHOD** -> gui.platform.products_fetcher.UserSubscriptionsFetchController.platformFetchCtx (Runtime class dictionary)